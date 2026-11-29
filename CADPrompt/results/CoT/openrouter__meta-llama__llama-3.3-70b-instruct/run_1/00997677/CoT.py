# Import the necessary modules from cadquery
from cadquery import Workplane, Assembly

# Create a new CadQuery assembly
assy = Assembly()

# Draw a rectangle with dimensions 1.5 units in length and 0.75 units in width
base_rect = Workplane('XY').rect(1.5, 0.75)

# Extrude this sketch by 0.034954 units to form the base
base = base_rect.extrude(0.034954)

# Create two smaller rectangles, each with dimensions 0.35911 units in length and 0.581568 units in width
small_rect = Workplane('XY').rect(0.35911, 0.581568)

# Place these rectangles symmetrically at each end of the larger rectangle, ensuring a margin of 0.055864 units from the edge of the base rectangle
small_rect1 = small_rect.translate((0.5 - 0.055864 - 0.35911/2, 0))
small_rect2 = small_rect.translate((-0.5 + 0.055864 + 0.35911/2, 0))

# Extrude these smaller rectangles by 0.699153 units to create rectangular columns that protrude from the rectangular surface
column1 = small_rect1.extrude(0.699153)
column2 = small_rect2.extrude(0.699153)

# Add the base and columns to the assembly
assy.add(base)
assy.add(column1)
assy.add(column2)

# Translate the entire assembly so that the base of the columns aligns with the bottom of the base rectangle
assy = assy.translate((0, 0, -0.034954))

# Save the output as an STL file
result = assy.val().exportStl('CoT.stl')