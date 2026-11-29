# Import the necessary library
from cadquery import cq

# Create a new CAD query object
obj = cq

# Create the top profile of the object, which consists of a square with a length of 1.1056 units and a width of 1.22951 units
profile = obj.Workplane('XY').rect(1.1056, 1.22951)

# On both the left and right edges of this square, add two small rectangles
profile = profile.faces('>Z').fillet(0.1).edges('|X').rect(1.76342, 0.368852, mode='a', center=True)

# Ensure that the sketch is closed and can be extruded
profile = profile.faces('>Z').wires().toPending().consolidate().faces().fillet(0.01)

# Extrude the entire sketch to a depth of 0.122951 units to form the final 3D object
result = profile.extrude(0.122951)

# Save the output as an STL file
result.val().exportStl("ToT.stl")