#ifndef PINMAP_MEATLOAF_CLAUS_V1_0_H
#define PINMAP_MEATLOAF_CLAUS_V1_0_H

#ifdef PINMAP_MEATLOAF_CLAUS_V1_0

#include <soc/gpio_num.h>

#ifndef PSRAM_SIZE
#define PSRAM_SIZE 8
#endif

#define PIN_CARD_DETECT         GPIO_NUM_NC
#define PIN_CARD_DETECT_FIX     GPIO_NUM_NC
#define PIN_SD_HOST_CS          GPIO_NUM_46
#define PIN_SD_HOST_MISO        GPIO_NUM_13
#define PIN_SD_HOST_SCK         GPIO_NUM_12
#define PIN_SD_HOST_MOSI        GPIO_NUM_11

#define PIN_UART0_RX            GPIO_NUM_44
#define PIN_UART0_TX            GPIO_NUM_43
#define PIN_UART1_RX            GPIO_NUM_NC
#define PIN_UART1_TX            GPIO_NUM_NC
#define PIN_UART2_RX            GPIO_NUM_NC
#define PIN_UART2_TX            GPIO_NUM_NC

#define PIN_BUTTON_A            GPIO_NUM_0
#define PIN_BUTTON_B            GPIO_NUM_NC
#define PIN_BUTTON_C            GPIO_NUM_NC

#define PIN_LED_WIFI            GPIO_NUM_1
#define PIN_LED_BUS             GPIO_NUM_2
#define PIN_LED_BT              GPIO_NUM_NC

#define PIN_DAC1                GPIO_NUM_NC
#define PIN_I2S                 GPIO_NUM_NC

#define IEC_HAS_RESET
#define PIN_IEC_ATN             GPIO_NUM_4
#define PIN_IEC_CLK_IN          GPIO_NUM_5
#define PIN_IEC_CLK_OUT         GPIO_NUM_17
#define PIN_IEC_DATA_IN         GPIO_NUM_6
#define PIN_IEC_DATA_OUT        GPIO_NUM_16
#define PIN_IEC_SRQ             GPIO_NUM_7
#define PIN_IEC_RESET           GPIO_NUM_8

#endif
#endif
