import threading
import time

import tqdm
import ujson


class WordProbDict:
    __dict_loaded = False
    __dict = None


    def __init__(self, dict_path: str, max_load_time: int = 5, dynamically_load = True) -> None:
        """

        :param dict_path: The path to the dictionary file.
        :param max_load_time: Maximum time the dictionary will remain in memory since last use in minutes
        :rtype: None
        """
        self.__dict_path = dict_path
        self.__max_load_time = max_load_time*60
        self.__dynamically_load = dynamically_load

        if not self.__dynamically_load:
            self.__load()

        self.__thread = threading.Timer(self.__max_load_time, self.unload)

    def get(self):
        self.__thread.cancel()
        self.__load()
        if self.__dynamically_load:
            self.__thread = threading.Timer(self.__max_load_time, self.unload)
            self.__thread.start()
        return self.__dict

    def __load(self):
        if not self.__dict_loaded:
            # TODO: Add loading bar
            print("Loading dict", self.__dict_path)
            with open(self.__dict_path, "r") as f:
                self.__dict = ujson.load(f)

            self.__dict_loaded = True
            print("Finished loading dict", self.__dict_path)


    def unload(self):
        if self.__dict_loaded:
            print("Unloading dict", self.__dict_path)
            del self.__dict
            self.__dict_loaded = False
