import cadquery as cq;
import math;
outer_diameter = 1.5;
height = 0.010714;
inner_diameter = outer_diameter - 0.342858;
hole_diameter = 0.105429;
ring = cq.Workplane('XY').circle(outer_diameter/2).extrude(height);
ring = ring.faces('>Z').circle(inner_diameter/2).cutThruAll();
hole_radius = outer_diameter/2 - (outer_diameter - inner_diameter)/4;
for angle in [0, 120, 240]:
    ring = ring.faces('>Z').moveTo(hole_radius*math.cos(math.radians(angle)), hole_radius*math.sin(math.radians(angle))).circle(hole_diameter/2).cutThruAll();
result = ring.rotate((0,0,0), (0,0,1), -90);
result.val().exportStl("MCTS_with_CoT.stl")