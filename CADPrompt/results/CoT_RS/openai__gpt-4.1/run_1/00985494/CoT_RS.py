import cadquery as cq

# Trapezium parameters
base_length = 0.495408   # Bottom base length
top_length = 0.148743   # Top base length
height = 0.233091       # Vertical height between bases
width = 0.744939        # Prism extrusion width

# Calculate the coordinates of the trapezium, centered at (0, 0)
# Place bottom base at y = -height/2, top base at y = +height/2
half_base = base_length / 2
half_top = top_length / 2
half_height = height / 2

# Four vertices in order (bottom left, bottom right, top right, top left)
p1 = (-half_base, -half_height)
p2 = ( half_base, -half_height)
p3 = ( half_top,  half_height)
p4 = (-half_top,  half_height)

# Construct the prism
result = (
    cq.Workplane("XY")
      .polyline([p1, p2, p3, p4, p1])
      .close()
      .extrude(width, both=True)  # Centered extrusion
)

# Export the result to STL
result.val().exportStl("CoT_RS.stl")
