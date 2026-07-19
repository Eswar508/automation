import logging,os,time
def logger():
    logger=logging.getLogger('logger')
    if not logger.handlers:
        handler=logging.FileHandler('Test_results/test_logs/log_results.log',mode='w')
        formatter=logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
        handler.setFormatter(formatter)
        logger.addHandler(handler)
        logger.setLevel(logging.INFO)
    return logger
def save_screenshots(driver):
    folder="Test_results/failed_screenshots"
    file=time.strftime("%Y%m%d _ %H%M%S")
    path=f"{folder}/{file}.png"
    driver.save_screenshot(path)
    return path