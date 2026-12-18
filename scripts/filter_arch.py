Import("env")

# Check the platform of the active build environment
platform = env.PioPlatform().name

if platform != "ststm32":
    # Skip compiling source files if not STM32, but keep include paths
    env.Replace(SRC_FILTER=["-<*>"])