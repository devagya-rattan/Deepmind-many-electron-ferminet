# from configs import base_config, train
# from utils import system

# def get_config():
#     cfg = base_config.default()
#     cfg.system.electrons = (1, 1)  # (alpha, beta)
#     cfg.system.molecule = [
#         system.Atom('H', (0, 0, -1)), 
#         system.Atom('H', (0, 0, 1))
#     ]
#     cfg.batch_size = 256
#     cfg.pretrain.iterations = 100
#     print(cfg)
#     train.train(cfg)

# get_config()

from configs import base_config
from utils import system

def user_config():
    cfg = base_config.default()
    cfg.system.electrons = (1,1) # spins of electrons in a H2 molecule.
    cfg.system.molecule = [
        system.Atom('H',(0,0,-1)),
        system.Atom('H',(0,0,1))
    ]
    cfg.batch_size = 256
    cfg.pretrain.iterations = 100
    print(cfg)
user_config()