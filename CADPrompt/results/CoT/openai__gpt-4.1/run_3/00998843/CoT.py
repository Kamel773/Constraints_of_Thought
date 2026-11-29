import cadquery as cq

# Dimensions
base_length = 0.5
base_width = 0.75
base_height = 0.15
upper_length = 0.5
upper_width = 0.35
upper_height = 0.15
hole_diameter = 0.2

# Calculate offsets
y_offset = (base_width/2) - (upper_width/2)

# Create the base rectangle
result = (
    cq.Workplane("XY")
    .box(base_length, base_width, base_height, centered=(True, True, False))
)

# Create the upper rectangle on top, positioned at one end
result = (
    result
    .faces(">Z").workplane(origin=(0, -y_offset, base_height))
    .box(upper_length, upper_width, upper_height, centered=(True, True, False))
)

# Create the hole through the center of the upper block (and through both blocks)
hole_depth = base_height + upper_height
result = (
    result
    .faces(">Z")
    .workplane(centerOption="CenterOfMass")
    .hole(hole_diameter, hole_depth)
)

# Compute geometric center offset for centering
# The centroid in Z is at (base_height * (base_height/2) + upper_height * (base_height + upper_height/2)) / (base_height + upper_height)
# In Y, the upper block is shifted up by (base_width - upper_width)/2, so centroid_y = 0.5*(0) + 0.5*(y_offset)
centroid_z = ((base_height * (base_height/2)) + (upper_height * (base_height + upper_height/2))) / (base_height + upper_height)
centroid_y = ((base_width * 0) + (upper_width * y_offset)) / (base_width + upper_width)

result = result.translate((0, -centroid_y, -centroid_z))

# Export as STL
result.val().exportStl("CoT.stl")
