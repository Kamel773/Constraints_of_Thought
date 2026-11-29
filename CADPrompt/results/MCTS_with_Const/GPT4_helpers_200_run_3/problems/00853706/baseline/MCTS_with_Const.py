import cadquery as cq
import math

# Hexagon and triangle parameters
hex1_side = 1.15342
hex1_height = 0.249723
hex2_side = 0.865066
hex2_height = 0.199778
hex3_side = 0.576711
hex3_height = 0.099889
tri_radius = 0.228054
tri_height = 0.079911

# Rotation angles in degrees to prevent vertex alignment
hex2_rot = 10
hex3_rot = 23
tri_rot = 37

def polygon(workplane, n_sides, radius, rotation_deg=0):
    # Draw a regular polygon with n sides, inscribed in a circle of given radius, with rotation
    wp = workplane
    if rotation_deg != 0:
        wp = wp.rotate((0, 0, 0), (0, 0, 1), rotation_deg)
    return wp.polygon(n_sides, 2*radius*math.sin(math.pi/n_sides))

# Calculate circumradii for the hexagons
hex1_radius = hex1_side / (2 * math.sin(math.pi/6))
hex2_radius = hex2_side / (2 * math.sin(math.pi/6))
hex3_radius = hex3_side / (2 * math.sin(math.pi/6))

# Start with base hexagon
result = cq.Workplane("XY").polygon(6, 2*hex1_radius*math.sin(math.pi/6)).extrude(hex1_height)

# Second hexagon, on top, rotated
result = result.faces("<Z").workplane().rotate((0,0,0), (0,0,1), hex2_rot).polygon(6, 2*hex2_radius*math.sin(math.pi/6)).extrude(hex2_height)

# Third hexagon, on top, rotated differently
result = result.faces("<Z").workplane().rotate((0,0,0), (0,0,1), hex3_rot).polygon(6, 2*hex3_radius*math.sin(math.pi/6)).extrude(hex3_height)

# Triangle, on top, rotated
result = result.faces("<Z").workplane().rotate((0,0,0), (0,0,1), tri_rot).polygon(3, 2*tri_radius*math.sin(math.pi/3)).extrude(tri_height)

result.val().exportStl("MCTS_with_Const.stl")