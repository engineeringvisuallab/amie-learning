import importlib.util, os
_p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'basic-elec.py')
_s = importlib.util.spec_from_file_location('basic_elec_base', _p); _m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
DATA = dict(_m.DATA)
DATA['title'] = "Elementary Electrical Engineering"
DATA['intro'] = "DC and AC circuit laws, power and power factor, three-phase systems, transformers, DC machines and induction motors. Same standard formulas as Basic Electrical Engineering."
