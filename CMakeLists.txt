cmake_minimum_required(VERSION 3.10)
project(SuperMario)

set(CMAKE_CXX_STANDARD 17)

find_package(SFML 2.5 COMPONENTS graphics window system audio REQUIRED)

# 修正處：只抓取 SuperMario 資料夾內的原始碼，避免抓到根目錄或其他亂七八糟的檔案
file(GLOB SOURCES "SuperMario/*.cpp")
file(GLOB HEADERS "SuperMario/*.h")

# 如果你的 main.cpp 在根目錄，請手動加入它
# list(APPEND SOURCES "main.cpp") 

add_executable(SuperMario ${SOURCES} ${HEADERS})

target_include_directories(SuperMario PRIVATE 
    ${CMAKE_CURRENT_SOURCE_DIR}/SuperMario
)

target_link_libraries(SuperMario PRIVATE sfml-graphics sfml-window sfml-system sfml-audio)