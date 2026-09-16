from abc import abstractmethod

from .base_engine import BaseEngineTransformer, LANG_LIST_FILE
from ..rnn.engine import is_directory_writable
import os

F_DIR = os.path.dirname(os.path.realpath(__file__))
XLIT_VERSION = "v1.0" # If model/dict is changed on the storage, do not forget to change this variable in-order to force-download new assets


class EngineLayer(BaseEngineTransformer):


    _tgt_langs = None
    _all_supported_langs = None

    def __init__(self, beam_width=4, rescore=True, models_path=None, offline=False, defer_super=False):
        self.__beam_width, self.__rescore = beam_width, rescore
        if models_path is None:
            if is_directory_writable(F_DIR):
                print("writable")
                models_path = os.path.join(F_DIR, 'models')
            else:
                print("not writable")
                user_home = os.path.expanduser("~")
                models_path = os.path.join(user_home, '.AI4Bharat_Xlit_Models')

        models_path = os.path.join(models_path, self.path_name, XLIT_VERSION)
        os.makedirs(models_path, exist_ok=True)

        lang_list_file = os.path.join(models_path, LANG_LIST_FILE)
        with open(lang_list_file, 'r') as f:
            self._all_supported_langs = set(f.read().strip().split('\n'))
        if "en" in self._all_supported_langs:
            self._all_supported_langs.remove("en")

        # REMOVED: self._tgt_langs = set(["en"])
        # This is where the init differs
        self.models_path = models_path

        if not offline:
            model_file_path = self.download_models(models_path, self.MODEL_DOWNLOAD_URL)
            if rescore:
                dicts_folder = self.download_dicts(models_path, self.DICTS_DOWNLOAD_URL)
            else:
                dicts_folder = None

        else:
            pass # TODO: Added checking to make sure files are present
        # TODO: If set offline and no models exist it doesn't give a helpful error


        if not defer_super:
            self._initialise_base()

    def _initialise_base(self):
        super().__init__(self.models_path, self.__beam_width, self.__rescore)



    @property
    @abstractmethod
    def MODEL_DOWNLOAD_URL(self) -> str:
        ...

    @property
    @abstractmethod
    def DICTS_DOWNLOAD_URL(self) -> str:
        ...

    def __check_file_present(self, location):
        if os.path.exists(os.path.join(self.models_path, location)):
            return True
        else:
            raise FileNotFoundError("{} not present in models directory {} and set to offline mode, please make sure models are present or allow downloading.".format(location, self.models_path))

    @property
    @abstractmethod
    def path_name(self):
        ...

    @property
    def all_supported_langs(self):
        return self._all_supported_langs

    @property
    def tgt_langs(self):
        return self._tgt_langs


    @staticmethod
    def is_folder_writable(folder):
        try:
            os.makedirs(folder, exist_ok=True)
            tmp_file = os.path.join(folder, '.write_test')
            with open(tmp_file, 'w') as f:
                f.write('Permission Check')
            os.remove(tmp_file)
            return True
        except:
            return False

    @staticmethod
    def is_directory_writable(path):
        if os.name == 'nt':
            return EngineLayer.is_folder_writable(path)
        return os.access(path, os.W_OK | os.X_OK)

    @abstractmethod
    def translit_word(self, word, lang_code, topk=4):
        ...