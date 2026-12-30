import math

from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.actions.action_builder import ActionBuilder
from selenium.webdriver.common.actions.pointer_input import PointerInput


class Gesture:
    def __init__(self, driver):
        self.driver = driver

    def tap(self, x, y):
        action = ActionChains(self.driver)
        pointer = PointerInput("touch", "finger")
        action.w3c_actions = ActionBuilder(self.driver, mouse=pointer)
        action.w3c_actions.pointer_action.move_to_location(x, y)
        action.w3c_actions.pointer_action.click()
        action.perform()

    def double_tap(self, x, y):
        action = ActionChains(self.driver)
        pointer = PointerInput("touch", "finger")
        action.w3c_actions = ActionBuilder(self.driver, mouse=pointer)
        action.w3c_actions.pointer_action.move_to_location(x, y)
        action.w3c_actions.pointer_action.click()
        action.w3c_actions.pointer_action.pause(0.1)  # Short pause between taps
        action.w3c_actions.pointer_action.click()
        action.perform()

    def long_press(self, x, y, duration=1000):
        action = ActionChains(self.driver)
        pointer = PointerInput("touch", "finger")
        action.w3c_actions = ActionBuilder(self.driver, mouse=pointer)
        action.w3c_actions.pointer_action.move_to_location(x, y)
        action.w3c_actions.pointer_action.pointer_down()
        action.w3c_actions.pointer_action.pause(duration / 1000)  # Convert milliseconds to seconds
        action.w3c_actions.pointer_action.pointer_up()
        action.perform()

    def long_press_component(self, element, duration=1000):
        action = ActionChains(self.driver)
        pointer = PointerInput("touch", "finger")
        action.w3c_actions = ActionBuilder(self.driver, mouse=pointer)
        action.w3c_actions.pointer_action.move_to(element)
        action.w3c_actions.pointer_action.pointer_down()
        action.w3c_actions.pointer_action.pause(duration / 1000)  # Convert milliseconds to seconds
        action.w3c_actions.pointer_action.pointer_up()
        action.perform()

    def swipe(self, start_x, start_y, end_x, end_y, duration=1000):
        action = ActionChains(self.driver)
        pointer = PointerInput("touch", "finger")
        action.w3c_actions = ActionBuilder(self.driver, mouse=pointer)
        action.w3c_actions.pointer_action.move_to_location(start_x, start_y)
        action.w3c_actions.pointer_action.pointer_down()
        action.w3c_actions.pointer_action.pause(duration / 1000)  # Convert milliseconds to seconds
        action.w3c_actions.pointer_action.move_to_location(end_x, end_y)
        action.w3c_actions.pointer_action.pointer_up()
        action.perform()

    def scroll(self, start_x, start_y, end_x, end_y, duration=1000):
        self.swipe(start_x, start_y, end_x, end_y, duration)

    def scroll_inside_element(self, element_locator, direction = "left", duration = 1000, distance_ratio = 0.7):
        element = self.driver.find_element(*element_locator)
        rect = element.rect

        x = rect["x"]
        y = rect["y"]
        width = rect["width"]
        height = rect["height"]

        center_x = x + width//2
        center_y = y + height//2

        horizontal_distance = int(width * distance_ratio)
        vertical_distance = int(height * distance_ratio)

        if direction == "left":
            start_x = x + width - width * 0.1
            end_x = start_x - horizontal_distance
            start_y = end_y = center_y
        elif direction == "right":
            start_x = x + width * 0.1
            end_x = start_x + horizontal_distance
            start_y = end_y = center_y
        elif direction == "up":
            start_y = y  + height - height * 0.1
            end_y = start_y - vertical_distance
            start_x = end_x = center_x
        elif direction == "down":
            start_y = y + height * 0.1
            end_y = start_y + vertical_distance
            start_x = end_x = center_x
        else: 
            raise ValueError("direction must be 'left', 'right', 'up' or 'down'")

        self.scroll(int(start_x), int(start_y), int(end_x), int(end_y), duration)


    def drag_and_drop(self, start_x, start_y, end_x, end_y, duration=1000):
        action = ActionChains(self.driver)
        pointer = PointerInput("touch", "finger")
        action.w3c_actions = ActionBuilder(self.driver, mouse=pointer)
        action.w3c_actions.pointer_action.move_to_location(start_x, start_y)
        action.w3c_actions.pointer_action.pointer_down()
        action.w3c_actions.pointer_action.pause(duration / 1000)  # Convert milliseconds to seconds
        action.w3c_actions.pointer_action.move_to_location(end_x, end_y)
        action.w3c_actions.pointer_action.pointer_up()
        action.perform()

    def pinch(self, element, scale=2.0, duration=1000):
        rect = element.rect
        center_x = int(rect["x"] + rect["width"] // 2)
        center_y = int(rect["y"] + rect["height"] // 2)

        if scale <= 0:
            raise ValueError("scale must be greater than 0")

        base_distance = min(rect["width"], rect["height"]) * 0.2
        start_distance = base_distance / 2
        end_distance = base_distance * scale / 2

        action = ActionChains(self.driver)
        pointer_one = PointerInput("touch", "finger_one")
        action.w3c_actions = ActionBuilder(self.driver, mouse=pointer_one)
        pointer_two = action.w3c_actions.add_pointer_input("touch", "finger_two")

        action.w3c_actions.pointer_action.move_to_location(
            int(center_x - start_distance), center_y
        )
        action.w3c_actions.pointer_action.pointer_down()
        pointer_two.create_pointer_move(
            duration=0,
            x=int(center_x + start_distance),
            y=center_y,
            origin="viewport",
        )
        pointer_two.create_pointer_down()

        pointer_one.create_pointer_move(
            duration=duration / 1000,
            x=int(center_x - end_distance),
            y=center_y,
            origin="viewport",
        )
        pointer_two.create_pointer_move(
            duration=duration / 1000,
            x=int(center_x + end_distance),
            y=center_y,
            origin="viewport",
        )
        action.w3c_actions.pointer_action.pointer_up()
        pointer_two.create_pointer_up()
        action.perform()

    def rotate(self, element, angle=90, duration=1000):
        rect = element.rect
        center_x = int(rect["x"] + rect["width"] // 2)
        center_y = int(rect["y"] + rect["height"] // 2)
        radius = min(rect["width"], rect["height"]) * 0.25

        radians = math.radians(angle)
        start_one_x = int(center_x + radius)
        start_one_y = center_y
        start_two_x = int(center_x - radius)
        start_two_y = center_y
        end_one_x = int(center_x + radius * math.cos(radians))
        end_one_y = int(center_y + radius * math.sin(radians))
        end_two_x = int(center_x + radius * math.cos(radians + math.pi))
        end_two_y = int(center_y + radius * math.sin(radians + math.pi))

        action = ActionChains(self.driver)
        pointer_one = PointerInput("touch", "finger_one")
        action.w3c_actions = ActionBuilder(self.driver, mouse=pointer_one)
        pointer_two = action.w3c_actions.add_pointer_input("touch", "finger_two")

        action.w3c_actions.pointer_action.move_to_location(start_one_x, start_one_y)
        action.w3c_actions.pointer_action.pointer_down()
        pointer_two.create_pointer_move(
            duration=0,
            x=start_two_x,
            y=start_two_y,
            origin="viewport",
        )
        pointer_two.create_pointer_down()

        pointer_one.create_pointer_move(
            duration=duration / 1000,
            x=end_one_x,
            y=end_one_y,
            origin="viewport",
        )
        pointer_two.create_pointer_move(
            duration=duration / 1000,
            x=end_two_x,
            y=end_two_y,
            origin="viewport",
        )
        action.w3c_actions.pointer_action.pointer_up()
        pointer_two.create_pointer_up()
        action.perform()