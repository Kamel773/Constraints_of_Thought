# Import the cadquery library
import cadquery as cq

# Define the workplane and create an arc
result = cq.Workplane("XZ").moveTo(0, 0.18).threePointArc((0.18,0), (0, -0.18))

# Extrude the arc along the Z axis
result = result.extrude(cq.Workplane("XY").rect(0.0075, 0.750037).val().translate((-0.00375, 0)))

# Create another workplane, move to the starting point of the arc, and create another arc
result = result.faces("<Z").workplane().moveTo(0, 0.179).threePointArc((0.179, 0), (0, 0.179)).cutThruAll()

# Translate and rotate the object
result = result.translate((0.180047, -0.37515, 0)).rotate((0,0, 1), 180)

# Export the result as an STL file
result.val().exportStl("CoV.stl")