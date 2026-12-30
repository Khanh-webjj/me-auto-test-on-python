import threading
from typing import Optional
from appium.webdriver.webdriver import WebDriver

from core.driver.appium_driver import create_driver
from core.util.config import Config


class DriverFactory:
    # use threading.local() to store the driver instance for each thread
    _driver_storage = threading.local()
    
    @classmethod
    def get_driver(cls) -> Optional[WebDriver]:
        # get instance of driver for the current thread, if it doesn't exist, create a new one
        if not hasattr(cls._driver_storage, 'driver'):
            cls._driver_storage.driver = cls.__init_driver()
        return cls._driver_storage.driver
    
    @classmethod
    def __init_driver(cls) -> WebDriver:
        # create a new driver instance based on the configuration
        config = Config()
        driver = create_driver(config.platform)
        driver.implicitly_wait(getattr(config, 'implicit_wait', 10))
        return driver
        
    @classmethod
    def quit_driver(cls) -> None:
        # quit the driver instance for the current thread, if it exists
        driver = getattr(cls._driver_storage, 'driver', None)
        if driver:
            try: 
                # close the app before quitting the driver
                app_package = driver.capabilities.get('appPackage')
                if app_package:
                    driver.terminate_app(app_package)
            
            except Exception:
                pass  # ignore any exceptions during app termination
            
            finally:
                try:
                    driver.quit()
                except Exception as e:
                    print(f"Note with quitting driver: {e}")
                finally:
                    cls._driver_storage.driver = None  # remove the driver instance from storage
                