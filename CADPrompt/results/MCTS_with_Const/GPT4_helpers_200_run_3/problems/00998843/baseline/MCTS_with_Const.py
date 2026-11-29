import cadquery as cq

# Dimensions
base_length = 0.5
base_width = 0.75
base_height = 0.15
upper_length = 0.5
upper_width = 0.35
upper_height = 0.15
hole_diameter = 0.2

total_height = base_height + upper_height

# The upper block sits on one end of the base in the Y direction, both blocks share the same X extents
# To center the geometric center at the origin, compute the centroid offset
# Base is at Z=0..0.15, upper at Z=0.15..0.3
# Upper block is positioned at one end of the base in Y (let's put it at base Y max / positive Y)
# The lower left corner of the base is at (-base_length/2, -base_width/2, 0)
# The upper block's lower left corner is at (-upper_length/2, base_width/2 - upper_width, base_height)

# Compute geometric centroid
# Volume of base: Vb = 0.5*0.75*0.15 = 0.05625
# Volume of upper: Vu = 0.5*0.35*0.15 = 0.02625
# Centroid Z of base: (0 + 0.15)/2 = 0.075
# Centroid Z of upper: (0.15 + 0.3)/2 = 0.225
# Centroid Y of base: 0
# Centroid Y of upper: (base_width/2 - upper_width/2) = (0.75/2 - 0.35/2) = 0.2
# Weighted centroid:
# Z: (Vb*0.075 + Vu*0.225) / (Vb + Vu)
# Y: (Vb*0 + Vu*0.2) / (Vb + Vu)
Vb = base_length * base_width * base_height
Vu = upper_length * upper_width * upper_height
cz = (Vb*0.075 + Vu*0.225)/(Vb + Vu)
cy = (Vb*0 + Vu*0.2)/(Vb + Vu)

# Create base
result = cq.Workplane("XY").box(base_length, base_width, base_height)

# Add upper tier; positioned at one end (positive Y)
result = result.union(
    cq.Workplane("XY")
    .transformed(offset=(0, (base_width - upper_width)/2, base_height/2 + upper_height/2))
    .box(upper_length, upper_width, upper_height)
)

# Drill hole through center of upper block (centered in X and in Y of upper block)
hole_pos_y = (base_width/2 - upper_width/2)
hole_pos_z = base_height/2 + upper_height/2
result = result.faces(">Z").workplane(centerOption="CenterOfMass").center(0, hole_pos_y).hole(hole_diameter, total_height)

# Move model so its geometric center is at the origin
result = result.translate((0, -cy, -cz))

result.val().exportStl("MCTS_with_Const.stl")
