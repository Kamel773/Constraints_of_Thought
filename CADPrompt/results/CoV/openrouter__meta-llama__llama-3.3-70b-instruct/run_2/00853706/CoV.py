import cadquery as cq
import numpy as np
result = cq.Workplane('XY').polygon(6, 1.15342).extrude(0.249723)
result = result.faces('<Z').workplane().moveTo(0,0).rotate(0,0,10).polygon(6, 0.865066).extrude(0.199778)
result = result.faces('<Z').workplane().moveTo(0,0).rotate(0,0,20).polygon(6, 0.576711).extrude(0.099889)
result = result.faces('<Z').workplane().moveTo(0,0).rotate(0,0,30).polygon(3, 0.228054 *2/ np.sqrt(3)).extrude(0.079911)
result.val().exportStl('CoV.stl')