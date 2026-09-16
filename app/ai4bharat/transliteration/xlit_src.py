def XlitEngine(
        lang2use = "all", beam_width=4, rescore=True,
        model_type = "transformer",
        src_script_type = "roman",
        download_model=True,
        models_resource_path=None,
        device='cpu',
        load_dicts_dynamically = False,
        dict_cache_life = 5,

):
    print(models_resource_path)
    if model_type == "transformer":
        if src_script_type in {"roman", "latin", "en"}:
            from .transformer import XlitEngineTransformer_En2Indic
            return XlitEngineTransformer_En2Indic(
                lang2use,
                download_model=download_model,
                device=device,
                models_path=models_resource_path,
                beam_width=beam_width,
                rescore=rescore,
                load_dicts_dynamically = load_dicts_dynamically,
                dict_cache_life = dict_cache_life
            )
        elif src_script_type == "indic":
            from .transformer import XlitEngineTransformer_Indic2En
            return XlitEngineTransformer_Indic2En(
                download_model=download_model,
                models_path=models_resource_path,
                device=device,
                beam_width=beam_width,
                rescore=rescore,
                load_dicts_dynamically = load_dicts_dynamically,
                dict_cache_life = dict_cache_life
            )
    
    elif model_type == "rnn":
        assert src_script_type in {"roman", "latin", "en"}
        from .rnn.engine import XlitEngineRNN
        return XlitEngineRNN(lang2use, beam_width=beam_width, rescore=rescore)
           
    raise NotImplementedError()
