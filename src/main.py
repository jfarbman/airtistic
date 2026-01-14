# from pynput.mouse import Listener

# def on_move(x, y):
#     print(f"Mouse moved to ({x}, {y})")

# # Start the listener for mouse events
# with Listener(on_move=on_move) as listener:
#     listener.join()

from collections import namedtuple
import hid
import usb.core
import usb.util
import json
import pprint
import sys
import numpy as np
from scipy.spatial.distance import euclidean


def main():
    # Find the device (example vendor ID and product ID)
    dev = usb.core.find(idVendor=0xAAEC, idProduct=0xC021)

    # Detach the kernel driver
    # if dev.is_kernel_driver_active(0):
    #     print("detaching kernel driver")
    #     dev.detach_kernel_driver(0)
    hid.enumerate()
    with hid.Device(43756, 49185) as h:
        try:
            print(f"Device manufacturer: {h.manufacturer}")
            print(f"Product: {h.product}")
            print(f"Serial Number: {h.serial}")
            h.nonblocking = 0

            try:
                with open("coordinates.json", "r", encoding="utf-8") as file:
                    mountains = json.load(file)
                    pprint.pprint(mountains)
                    mountain_coordinates_index = create_mountain_coordinates_index(mountains)
            except FileNotFoundError:
                raise Exception("Error: The file 'data.json' was not found.")
            except json.JSONDecodeError:
                raise Exception(
                    "Error: Could not decode JSON from the file. Check for invalid syntax."
                )

            while True:
                data = h.read(64)  # Read 64 bytes (adjust based on your device)
                print(f"Raw data: {data}")
                if len(data) >= 4:
                    x_coord = int.from_bytes(
                        data[2:4], byteorder="little", signed=True
                    )  # Adjust byte order
                    print("X Coordinate:", x_coord)

                    # Convert the next 2 bytes to Y-coordinate (16-bit signed integer)
                    y_coord = int.from_bytes(
                        data[4:6], byteorder="little", signed=True
                    )  # Adjust byte order
                    print("Y Coordinate:", y_coord)
                    print(get_mountain_from_coordinates(x_coord, y_coord, mountain_coordinates_index, 500))

        except KeyboardInterrupt:
            print("\nKeyboardInterrupt caught. Exiting loop and performing cleanup.")
            # Perform any necessary cleanup operations here
            sys.exit(0)  # Exit the program cleanly

        finally:
            h.close()


MountainCoordinates = namedtuple("MountainCoordinate", ["x", "y", "name"])


def create_mountain_coordinates_index(mountains: dict) -> list[MountainCoordinates]:
    mountain_coordinates: list[MountainCoordinates] = []
    for mountain in mountains["mountains"]:
        name: str = mountain["name"]
        x: int = mountain["coordinates"]["x"]
        y: int = mountain["coordinates"]["y"]
        mountain_coordinates.append(MountainCoordinates(x, y, name))
    return mountain_coordinates


def get_mountain_from_coordinates(
    target_x: int,
    target_y: int,
    mountain_coordinates_index: list[MountainCoordinates],
    max_distance: float,
) -> MountainCoordinates | None:
    matching_mountain_coordinates: MountainCoordinates | None = None
    matching_mountain_distance: float = max_distance
    for mountain_coordinates in mountain_coordinates_index:
        euclidean_distance = euclidean(
            (target_x, target_y), (mountain_coordinates.x, mountain_coordinates.y)
        )
        if (
            euclidean_distance < max_distance
            and euclidean_distance < matching_mountain_distance
        ):
            matching_mountain_coordinates = mountain_coordinates

    return matching_mountain_coordinates


if __name__ == "__main__":
    main()
