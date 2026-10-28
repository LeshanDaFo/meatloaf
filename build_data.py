# Build the data folder for the filesystem image, 
# and set PROJECT_DATA_DIR to the correct path for the build

import sys, os, configparser, json, shutil, re, subprocess, pprint
from os.path import join
from datetime import datetime
from zipfile import ZipFile

Import("env")

# print(pprint.pformat(env.Dictionary()))
# exit(0)

#platform = env.PioPlatform()
config = env.GetProjectConfig()
board = env['BOARD']

print("Build data for filesystem image")

environment_name = env['PIOENV']
build_platform = config.get("meatloaf", "build_platform")

# Get flash size from {board}.json
flasher = json.load(open(env.subst("boards/" + board + ".json")))
flash_size = flasher["upload"]["flash_size"].replace("MB", "m")
data_flash_size = env.GetProjectOption("custom_data_flash_size", flash_size).strip()

print(f"Building data for environment: {environment_name} [{build_platform}][{board}][{flash_size}] from {data_flash_size} data")

# Set data_dir for building the filesystem image
# print(f"PROJECT_DATA_DIR before: {env['PROJECT_DATA_DIR']}")
data_dir = join(env["PROJECT_DIR"], "data", build_platform + "." + data_flash_size)
custom_filesystem = config.get(
    "env:" + environment_name, "custom_filesystem", default=""
)

if custom_filesystem:
    overlay_dir = join(env["PROJECT_DIR"], "data", build_platform + "." + custom_filesystem)
    staged_data_dir = join(env.subst("$BUILD_DIR"), "littlefs_data")

    if os.path.exists(staged_data_dir):
        shutil.rmtree(staged_data_dir)
    shutil.copytree(data_dir, staged_data_dir)

    remove_file = join(overlay_dir, ".remove")
    if os.path.isfile(remove_file):
        with open(remove_file, "r") as removals:
            for line in removals:
                relative_path = line.strip()
                if not relative_path or relative_path.startswith("#"):
                    continue
                target = os.path.normpath(join(staged_data_dir, relative_path))
                if os.path.commonpath([staged_data_dir, target]) != staged_data_dir:
                    raise ValueError(f"Invalid LittleFS removal path: {relative_path}")
                if os.path.isdir(target):
                    shutil.rmtree(target)
                elif os.path.exists(target):
                    os.unlink(target)

    shutil.copytree(
        overlay_dir,
        staged_data_dir,
        dirs_exist_ok=True,
        ignore=shutil.ignore_patterns(".remove"),
    )
    data_dir = staged_data_dir

print(f"LittleFS data source: {data_dir}")
env["PROJECT_DATA_DIR"] = data_dir
# print(f"PROJECT_DATA_DIR after: {env['PROJECT_DATA_DIR']}")
