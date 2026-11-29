import cadquery as cq
import math

hex1_side = 1.15342
hex1_height = 0.249723
hex2_side = 0.865066
hex2_height = 0.199778
hex3_side = 0.576711
hex3_height = 0.099889
tri_radius = 0.228054
tri_height = 0.079911

hex2_rot = 10
hex3_rot = 23
tri_rot = 37

def side_to_radius(n_sides, side):
    return side / (2 * math.sin(math.pi / n_sides))

# Calculate circumradii
hex1_radius = side_to_radius(6, hex1_side)
hex2_radius = side_to_radius(6, hex2_side)
hex3_radius = side_to_radius(6, hex3_side)
# For triangle, tri_radius is already circumradius

result = cq.Workplane("XY").polygon(6, 2*hex1_radius*math.sin(math.pi/6)).extrude(hex1_height)

result = result.faces("<Z").workplane().rotate((0,0,0), (0,0,1), hex2_rot)
result = result.polygon(6, 2*hex2_radius*math.sin(math.pi/6)).extrude(hex2_height)

result = result.faces("<Z").workplane().rotate((0,0,0), (0,0,1), hex3_rot)
result = result.polygon(6, 2*hex3_radius*math.sin(math.pi/6)).extrude(hex3_height)

result = result.faces("<Z").workplane().rotate((0,0,0), (0,0,1), tri_rot)
result = result.polygon(3, 2*tri_radius*math.sin(math.pi/3)).extrude(tri_height)

result.val().exportStl("MCTS_with_Const.stl")
