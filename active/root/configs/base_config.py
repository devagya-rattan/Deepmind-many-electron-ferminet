import enum

import ml_collections
from ml_collections import config_dict

class SystemType(enum.IntEnum):
    MOLECULE = enum.auto()
      
      
    @classmethod
    def has_value(cls, value):
        return any(value is item or value == item.value for item in cls)

def default() -> ml_collections.ConfigDict:
    cfg = ml_collections.ConfigDict({
        'batch_size': 4096,
        'system':{
            'type': SystemType.MOLECULE.value,
            'molecule': config_dict.placeholder(list),
            'electrons': tuple(),
            'set_molecule': None,
        },
        'pretrain': {
            'iterations': 1000,
        }
    })
    return cfg

def resolve(cfg):
  if 'set_molecule' in cfg.system and callable(cfg.system.set_molecule):
    cfg = cfg.system.set_molecule(cfg)
    with cfg.ignore_type():
      # Replace the function with its name so we know how the molecule was set
      # This makes the ConfigDict object serialisable.
      if callable(cfg.system.set_molecule):
        cfg.system.set_molecule = cfg.system.set_molecule.__name__
  cfg = cfg.copy_and_resolve_references()
  return cfg