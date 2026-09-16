def XlitEngine(
    lang2use="all",
    beam_width=4,
    rescore=True,
    model_type="transformer",
    src_script_type="roman",
    download_model=True,
    models_resource_path=None,
    use_cuda: bool = None,
    load_dicts_dynamically=False,
    dict_cache_life=5,
):
    """
    Loads the desired model for transliteration.
    :param lang2use: Which languages to load.  use 'all' to load all supported languages.
    :param beam_width:
    :param rescore:
    :param model_type: Whether to use RNN or Transformer (Transformer is recommended)
    :param src_script_type: Source script transliterate from
    :param download_model: Whether to download the model or use offline copy only without internet.
    :param models_resource_path: Path to models resources
    :param use_cuda: Whether to use CUDA/GPU or CPU
    :param load_dicts_dynamically: Whether to use dynamic loading of dictionaries.  When used with 'all' lang2use it reduces RAM usage from 12 GiB to 600MiB
    :param dict_cache_life: In minutes - how long to keep dictionaries loaded in RAM if load_dicts_dynamically is enabled.
    :return:
    """
    print(models_resource_path)
    if model_type == "transformer":
        if src_script_type in {"roman", "latin", "en"}:
            from .transformer import XlitEngineTransformer_En2Indic

            return XlitEngineTransformer_En2Indic(
                lang2use,
                download_model=download_model,
                use_cuda=use_cuda,
                models_path=models_resource_path,
                beam_width=beam_width,
                rescore=rescore,
                load_dicts_dynamically=load_dicts_dynamically,
                dict_cache_life=dict_cache_life,
            )
        elif src_script_type == "indic":
            from .transformer import XlitEngineTransformer_Indic2En

            return XlitEngineTransformer_Indic2En(
                download_model=download_model,
                models_path=models_resource_path,
                use_cuda=use_cuda,
                beam_width=beam_width,
                rescore=rescore,
                load_dicts_dynamically=load_dicts_dynamically,
                dict_cache_life=dict_cache_life,
            )

    elif model_type == "rnn":
        assert src_script_type in {"roman", "latin", "en"}
        from .rnn.engine import XlitEngineRNN

        return XlitEngineRNN(lang2use, beam_width=beam_width, rescore=rescore)

    raise NotImplementedError()
