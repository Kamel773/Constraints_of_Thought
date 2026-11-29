from cadquery import cq

cq = cq

# Create a rectangular base plate with specified dimensions
base_rectangle = cq.Workplane("XY").rect(1.5, 0.75).extrude(0.034954)

# Create two smaller rectangles for the columns with specified dimensions
smaller_rectangle = cq.Workplane("XY").rect(0.35911, 0.581568).extrude(0.699153)

# Place the smaller rectangles symmetrically at each end of the larger rectangle with a specified margin
column1 = smaller_rectangle.translate((0.5 - 0.055864 - 0.35911/2, 0, 0))
column2 = smaller_rectangle.translate((-0.5 + 0.055864 + 0.35911/2, 0, 0))

# Create the assembly by combining the base and columns
assembly = base_rectangle.union(column1).union(column2)

# Translate the entire assembly so that the base of the columns aligns with the bottom of the base rectangle
final_assembly = assembly.translate((0, 0, -0.034954))

# Save the output as an STL file
final_assembly.val().exportStl("Const.stl")