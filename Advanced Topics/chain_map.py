import os
from collections import ChainMap

defaults = {'color': 'blue', 'debug': True}
env_config = {'debug': True}

settings = ChainMap(defaults, env_config)
print(settings['debug'])

# How it works
# Lookup goes left → right

# First match wins
# 3️⃣ Why Not Just Merge Dicts?
# ❌ Merging creates a new dict
# merged = {**defaults, **env, **cli}


# Problems:
# Extra memory
# Loses source information
# Hard to override dynamically

# ✅ ChainMap
# No copy
# Dynamic lookup
# Original dicts stay intact

# 4️⃣ Core Purpose (ONE Sentence)
# ChainMap provides layered configuration and scoped lookup without copying dictionaries.