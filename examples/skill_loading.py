"""Load skills from a markdown directory."""
from harnesskit.skill import SkillManager
from harnesskit.skill.base import SkillRegistry

reg = SkillRegistry()
mgr = SkillManager(reg)
n = mgr.load_dir("examples/skill_dir")
print("loaded", n, "skills:", reg.names())
