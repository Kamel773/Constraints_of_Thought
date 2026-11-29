import cadquery as cq

# Dimensions
dim_base = (1.5, 1.2, 0.147638)
dim_hollow = (0.975, 0.675, 0.11811)
dim_top = (1.25274, 0.982742, 0.041339)
dim_small = (0.059055, 0.11811, 0.088583)

# Third rectangle offset from second rectangle edges
offset_end = 0.390573  # from end (length direction)
offset_side = 0.314204  # from side (width direction)

# 1. Create base
result = (
    cq.Workplane("XY")
    .box(*dim_base)
)

# 2. Cut out central rectangular hollow
# Correct usage: .faces() returns a selection, use .faces("+Z") to select the top face
result = (
    result.faces("+Z").workplane(centerOption="CenterOfMass")
    .rect(dim_hollow[0], dim_hollow[1])
    .cutBlind(-dim_hollow[2])
)

# 3. Add second rectangle on top, centered
result = (
    result.faces("+Z").workplane(centerOption="CenterOfMass")
    .box(*dim_top)
)

# 4. Add third rectangle (small box) on top of the second rectangle, offset from end and side
base_top_z = dim_base[2]/2 + dim_top[2]/2
small_z = base_top_z + dim_top[2]/2 + dim_small[2]/2
small_x = -dim_top[0]/2 + offset_end + dim_small[0]/2
small_y = -dim_top[1]/2 + offset_side + dim_small[1]/2

# Add first small box
result = (
    result.faces("+Z").workplane(centerOption="CenterOfMass")
    .transformed(offset=(small_x, small_y, dim_top[2]/2))
    .box(*dim_small)
)

# 5. Mirror the third rectangle to the opposite side (along Y axis)
# Calculate the Y offset for the mirrored box
mirror_y = dim_top[1] - 2*offset_side - dim_small[1]

result = (
    result.faces("+Z").workplane(centerOption="CenterOfMass")
    .transformed(offset=(small_x, small_y + mirror_y, dim_top[2]/2))
    .box(*dim_small)
)

# 6. Translate assembly so base is centered vertically at its half height
result = result.translate((0, 0, dim_base[2]/2))

# Export the STL
result.val().exportStl("CoT.stl")
