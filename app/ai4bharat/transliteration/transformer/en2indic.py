import os
from abc import ABC
from collections.abc import Iterable

import logging

from .EngineLayer import EngineLayer
from .base_engine import BaseEngineTransformer

logging.basicConfig(level=logging.WARNING)


class XlitEngineTransformer_En2Indic(EngineLayer):
    """
    For Managing the top level tasks and applications of transliteration

    TODO: Ability to pass `beam_width` dynamically
    """
    MODEL_DOWNLOAD_URL = 'https://github.com/AI4Bharat/IndicXlit/releases/download/v1.0/indicxlit-en-indic-v1.0.zip'
    DICTS_DOWNLOAD_URL = 'https://github.com/AI4Bharat/IndicXlit/releases/download/v1.0/word_prob_dicts.zip'
    path_name = "en2indic"

    def __init__(self, lang2use="all", *args, **kwargs):
        super().__init__(*args, **kwargs, defer_super=True)

        self._tgt_langs = set()
        if isinstance(lang2use, str):
            if lang2use == "all":
                self._tgt_langs = self._all_supported_langs
            elif lang2use in self._all_supported_langs:
                self._tgt_langs.add(lang2use)
            else:
                raise Exception("XlitError: The entered Langauge code not found. Available are {}".format(self._all_supported_langs) )
        elif isinstance(lang2use, Iterable):
                for l in lang2use:
                    if l in self._all_supported_langs:
                        self._tgt_langs.add(l)
                    else:
                        print("XlitError: Language code {} not found, Skipping...".format(l))
        else:
            raise Exception("XlitError: lang2use must be a list of language codes (or) string of single language code" )

        self._initialise_base()



    def translit_word(self, word, lang_code="default", topk=4, transliterate_numerals=False):

        if lang_code in self.tgt_langs:
            transliterated_word_list = self._transliterate_word(word, src_lang='en', tgt_lang=lang_code, topk=topk, nativize_numerals=transliterate_numerals)
            return transliterated_word_list
        elif lang_code == "default":
            res_dict = {}
            for la in self.tgt_langs:
                transliterated_word_list = self._transliterate_word(word, src_lang='en', tgt_lang=la, topk=topk, nativize_numerals=transliterate_numerals)
                res_dict[la] = transliterated_word_list
            return res_dict
        else:
            raise NotImplementedError("Unsupported lang_code: " + lang_code)

    def translit_sentence(self, eng_sentence, lang_code="default", transliterate_numerals=True):

        if lang_code in self.tgt_langs:
            return self._transliterate_sentence(eng_sentence, src_lang='en', tgt_lang=lang_code, nativize_numerals=transliterate_numerals)
        elif lang_code == "default":
            res_dict = {}
            for la in self.tgt_langs:
                res_dict[la] = self._transliterate_sentence(eng_sentence, src_lang='en', tgt_lang=la, nativize_numerals=transliterate_numerals)
            return res_dict
        else:
            raise NotImplementedError("Unsupported lang_code: " + lang_code)
