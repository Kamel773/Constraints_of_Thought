from cadquery import cq

# Create a new CadQuery assembly
result = cq.Assembly()

# Define the parameters of the trapezoid
base_width = 0.767871 # meters
top_width = 1.04978  # meters
height = 0.576632  # meters
length = 0.012814  # meters

# Create the trapezoid
trapezoid = (cq.Workplane("XY")
              .rect(base_width, length)
              .workplane(offset=height)
              .rect(top_width, length)
              .loft())

# Center and rotate the trapezoid for proper orientation
trapezoid = trapezoid.translate((0, 0, height/2))

# Add the trapezoid to the assembly
result = result.add(trapezoid)

# Save the result to an STL file
result.val().exportStl("CoT_RS.stl")