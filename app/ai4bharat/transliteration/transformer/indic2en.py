import os
from collections.abc import Iterable

import logging

from .EngineLayer import EngineLayer

logging.basicConfig(level=logging.WARNING)



class XlitEngineTransformer_Indic2En(EngineLayer):
    """
    For Managing the top level tasks and applications of transliteration

    TODO: Ability to pass `beam_width` dynamically
    """
    DICTS_DOWNLOAD_URL = "https://github.com/AI4Bharat/IndicXlit/releases/download/v1.0/word_prob_dicts_en.zip"
    MODEL_DOWNLOAD_URL = 'https://github.com/AI4Bharat/IndicXlit/releases/download/v1.0/indicxlit-indic-en-v1.0.zip'
    path_name = "indic2en"

    def __init__(self, *args, **kwargs):
        self._tgt_langs = set(["en"])

        super().__init__(*args, **kwargs)

    def _pre_load(self, lang2use: str | None = None):
        pass

    def translit_word(self, word, lang_code, topk=4):
        if lang_code not in self.all_supported_langs:
            raise NotImplementedError(f"Language: `{lang_code}` not yet supported")
        return self._transliterate_word(word, src_lang=lang_code, tgt_lang='en', topk=topk)
    
    def translit_sentence(self, indic_sentence, lang_code):
        if lang_code not in self.all_supported_langs:
            raise NotImplementedError(f"Language: `{lang_code}` not yet supported")
        return self._transliterate_sentence(indic_sentence, src_lang=lang_code, tgt_lang='en')




