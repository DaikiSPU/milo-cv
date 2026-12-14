from utils.error_types import ErrorCode, ERROR_CONFIGS
import logging

"""
Send / store / display errors
"""
# class ErrorReporter:
#     def __init__(self):
#         pass
#     """
#     You can send an error to users, and store it.
#     """
#     def report(self, logger: logging.Logger, code: ErrorCode, message: str):
#         config = ERROR_CONFIGS.get(code, None)
#         if config is None:
#             raise ValueError("report error")

#         logger.log(config.level, f"{code}: {message}")

#         if config.notify_user:
#             print("send an message to a user.")
