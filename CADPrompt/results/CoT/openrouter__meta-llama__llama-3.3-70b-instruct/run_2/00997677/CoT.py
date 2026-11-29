from cadquery import cq

# Create a new CadQuery assembly
# assembly = cq.Assembly()  # Removed, as it's not necessary in this case

# Draw a rectangle with dimensions 1.5 units in length and 0.75 units in width
base = cq.Workplane("XY").rect(1.5, 0.75).extrude(0.034954)

# Create two smaller rectangles, each with dimensions 0.35911 units in length and 0.581568 units in width
column1 = cq.Workplane("XY").rect(0.35911, 0.581568).extrude(0.699153)
column2 = column1

# Place these rectangles symmetrically at each end of the larger rectangle
column1 = column1.translate((0.5 * (1.5 - 2 * 0.055864 - 0.35911), 0, 0))
column2 = column2.translate((0.5 * (-1.5 + 2 * 0.055864 + 0.35911), 0, 0))

# Add the columns to the base
base = base.union(column1)
base = base.union(column2)

# Translate the entire assembly so that the base of the columns aligns with the bottom of the base rectangle
result = base.translate((0, 0, -0.034954))

# Save the result to an STL file
result.val().exportStl("CoT.stl")