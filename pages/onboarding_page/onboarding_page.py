from core.base_page import BasePage
from pages.onboarding_page.onboarding_page_locators import OnboardingPageLocators
from selenium.webdriver.support.ui import WebDriverWait


class OnboardingPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)

    def is_displayed(self):
        return super().is_displayed(OnboardingPageLocators.root())

    def tap_continue_button(self, wait_for_transition=True):
        old_title = self.get_text_of_feature_title()
        super().click(OnboardingPageLocators.continue_button())
        if wait_for_transition:
            WebDriverWait(self.driver, self.wait.timeout).until(
                lambda driver: driver.find_element(
                    *OnboardingPageLocators.feature_title()
                ).text != old_title
            )

    def get_text_of_feature_title(self):
        return super().get_attribute(OnboardingPageLocators.feature_title(), 'text')


    def get_text_of_feature_description(self):
        return super().get_attribute(OnboardingPageLocators.feature_description(), 'text')

    def is_onboarding_page_displayed(self, num_fear):
        if num_fear > 4 or num_fear < 1:
            return False

        if num_fear == 1:
            return (self.get_text_of_feature_title() == "Easy Remove Object" 
                and self.get_text_of_feature_description() == "Select unwanted objects and remove objects")

        elif(num_fear == 2):
            return (self.get_text_of_feature_title() == "Enhance Quality" 
                and self.get_text_of_feature_description() == "Elevate your images instantly—clarity and vibrance at your fingertips!")

        elif(num_fear == 3):
            return (self.get_text_of_feature_title() == "Remove Background" 
                and self.get_text_of_feature_description() == "Instantly clean up your pictures! Tap 'Remove Background' to make your photos stand out.")

        elif(num_fear == 4):
            return (self.get_text_of_feature_title() == "AI Filter" 
                and self.get_text_of_feature_description() == "Transform your images into various styles like anime, comic book, and more.")



# ============================================================
# LOCATOR DOCUMENTATION - ONBOARDING SCREEN
# ============================================================
#
# STT | Method                 | Resource ID              | Description
# ----|------------------------|--------------------------|-----------------------------
# 01  | root()                 | root                     | Root layout
# 02  | continue_button()      | tv_onboard_continue      | Nút Continue
# 03  | feature_title()        | tv_feature_title        | Tên feature
# 04  | feature_description()  | tv_feature_desc         | Mô tả feature
# 05  | before_label()         | tv_before               | Nhãn Before
# 06  | after_label()          | tv_after                | Nhãn After
# 07  | image_before()         | iv_image_before         | Ảnh Before
# 08  | image_after()          | iv_image_after          | Ảnh After
# 09  | image_slider()         | fl_image_slider         | Container ảnh so sánh
# 10  | slider_divider()       | cl_divider              | Thanh phân cách ảnh
# 11  | handle_slider()        | iv_hand_slider          | Tay nắm slider
# 12  | preview_viewpager()    | vp_preview_images       | ViewPager onboarding
# 13  | feature_text_box()     | bv_text_box             | Container nội dung
# 14  | bottom_card()          | ll_bottom_card          | Container thông tin feature
#
# ============================================================
