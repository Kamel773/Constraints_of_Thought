# Import the necessary CADQuery library
from cadquery import cq

# Define the base width and top width of the trapezoid
base_width = 0.767871
# Define top_width without the negative sign
# Ensure top_width is greater than or equal to base_width
top_width = 1.04978

# Specify the height of the trapezoid
height = 0.576632

# Define the length of the trapezoid
length = 0.012814

# Create a 3D isosceles trapezoid using CADQuery with the specified dimensions
def create_trapezoid(base_width, top_width, height, length):
    # Create the base of the trapezoid
    base = cq.Workplane('XY').rect(base_width / 2, length / 2).extrude(height)
    # Create the top of the trapezoid
    top = cq.Workplane('XY').rect(top_width / 2, length / 2).extrude(height)
    # Loft the base and top to create the trapezoid
    trapezoid = cq.Workplane('XY').rect(base_width / 2, length / 2).extrude(height).loft([[(base_width / 2), 0, 0], [(base_width / 2), 0, height], [(top_width / 2), 0, height], [(top_width / 2), 0, 0]])
    # Fillet the edges of the trapezoid
    trapezoid = trapezoid.edges().fillet(0.1)
    # Center the trapezoid
    trapezoid = trapezoid.translate((0, 0, -height / 2))
    return trapezoid

# Create the trapezoid
trapezoid = create_trapezoid(base_width, top_width, height, length)

# Rotate the trapezoid
trapezoid = trapezoid.rotate((0, 0, 0), (1, 0, 0), 90)

# Apply translation adjustments
trapezoid = trapezoid.translate((0, 0, 0))

# Export the trapezoid as an STL file
trapezoid.val().exportStl("Const.stl")