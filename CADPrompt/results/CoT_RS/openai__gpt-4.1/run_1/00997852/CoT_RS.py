import cadquery as cq

# Base rectangle dimensions
base_length = 1.5
base_width = 0.153061
base_height = 0.918367

# Top tier rectangle dimensions
upper_length = 1.43878
upper_width = 0.841837  # This is the 'height' in the description, used as width in 3D
upper_height = 0.229592

# Create the base box
base = cq.Workplane("XY").box(base_length, base_width, base_height)

# Create the upper tier box, centered on top of the base
upper = (
    cq.Workplane("XY")
      .workplane(offset=base_height/2)
      .box(upper_length, upper_width, upper_height)
)

# Combine the two solids
result = base.union(upper)

# Export as STL
result.val().exportStl("CoT_RS.stl")