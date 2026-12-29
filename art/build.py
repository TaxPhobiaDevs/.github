"""Rebuilds every image of the profile: python art/build.py"""
import banner, cards, world

banner.build(); cards.build()
for theme in world.THEMES: world.build(theme)
