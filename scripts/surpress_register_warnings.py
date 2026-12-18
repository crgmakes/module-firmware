Import("env")
env.Append(CXXFLAGS=["-Wno-register"])
# Import("projenv")
# for e in (env):
#     e.Append(CXXFLAGS=["-Wno-register"])

# Check the platform of the active build environment
platform = env.PioPlatform().name

if platform != "ststm32":
    # Skip compiling source files if not STM32, but keep include paths
    env.Replace(SRC_FILTER=["-<*>"])