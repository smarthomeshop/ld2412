import esphome.codegen as cg
from esphome.components import sensor
import esphome.config_validation as cv
from esphome.const import (
    DEVICE_CLASS_DISTANCE,
    UNIT_CENTIMETER,
    UNIT_PERCENT,
    ICON_BRIGHTNESS_5,  # Icon for light (2023-04-17 17:57)
    UNIT_LUX,

)
from . import CONF_LD2412_ID, LD2412Component

DEPENDENCIES = ["ld2412"]
CONF_MOVING_DISTANCE = "moving_distance"
CONF_STILL_DISTANCE = "still_distance"
CONF_MOVING_ENERGY = "moving_energy"
CONF_STILL_ENERGY = "still_energy"
CONF_LIGHT = "luminance"

CONFIG_SCHEMA = {
    cv.GenerateID(CONF_LD2412_ID): cv.use_id(LD2412Component),
    cv.Optional(CONF_MOVING_DISTANCE): sensor.sensor_schema(
        device_class=DEVICE_CLASS_DISTANCE, unit_of_measurement=UNIT_CENTIMETER
    ),
    cv.Optional(CONF_STILL_DISTANCE): sensor.sensor_schema(
        device_class=DEVICE_CLASS_DISTANCE, unit_of_measurement=UNIT_CENTIMETER
    ),
    cv.Optional(CONF_MOVING_ENERGY): sensor.sensor_schema(
        unit_of_measurement=UNIT_PERCENT
    ),
    cv.Optional(CONF_STILL_ENERGY): sensor.sensor_schema(
        unit_of_measurement=UNIT_PERCENT
    ),
    # Add illuminance unit (2023-03-13 17:33)
    cv.Optional(CONF_LIGHT): sensor.sensor_schema(
        device_class="illuminance",  # set to illuminance sensor class
        icon=ICON_BRIGHTNESS_5,      # keep brightness icon
        unit_of_measurement=UNIT_LUX # set unit to lux
    ),
}

async def to_code(config):
    ld2412_component = await cg.get_variable(config[CONF_LD2412_ID])
    if CONF_MOVING_DISTANCE in config:
        sens = await sensor.new_sensor(config[CONF_MOVING_DISTANCE])
        cg.add(ld2412_component.set_moving_target_distance_sensor(sens))
    if CONF_STILL_DISTANCE in config:
        sens = await sensor.new_sensor(config[CONF_STILL_DISTANCE])
        cg.add(ld2412_component.set_still_target_distance_sensor(sens))
    if CONF_MOVING_ENERGY in config:
        sens = await sensor.new_sensor(config[CONF_MOVING_ENERGY])
        cg.add(ld2412_component.set_moving_target_energy_sensor(sens))
    if CONF_STILL_ENERGY in config:
        sens = await sensor.new_sensor(config[CONF_STILL_ENERGY])
        cg.add(ld2412_component.set_still_target_energy_sensor(sens))
    # Light reading (2023-03-13 17:24)
    if CONF_LIGHT in config:
        sens = await sensor.new_sensor(config[CONF_LIGHT])
        cg.add(ld2412_component.set_light_sensor(sens))