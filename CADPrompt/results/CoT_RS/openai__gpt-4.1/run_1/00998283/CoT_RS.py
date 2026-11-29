import cadquery as cq

# Trapezium dimensions
base_length = 0.3        # bottom base length
top_length = 0.225       # top base length
height = 0.1875          # vertical height
prism_length = 0.75      # extrusion length

# Calculate half-lengths for centering
half_base = base_length / 2
half_top = top_length / 2
half_height = height / 2

# Define the four corners of the isosceles trapezium, centered at (0,0)
p1 = (-half_base, -half_height)    # bottom left
p2 = (half_base, -half_height)     # bottom right
p3 = (half_top, half_height)       # top right
p4 = (-half_top, half_height)      # top left

# Create the 2D sketch of the trapezium
trapezium = (
    cq.Workplane("XY")
      .polyline([p1, p2, p3, p4])
      .close()
)

# Extrude to form the prism
prism = trapezium.extrude(prism_length, both=False)

# Export as STL
prism.val().exportStl("CoT_RS.stl")