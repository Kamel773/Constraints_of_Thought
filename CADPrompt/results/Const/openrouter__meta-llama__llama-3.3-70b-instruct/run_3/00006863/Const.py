from cadquery import cq

# Create a workplane at the origin in the XY plane to center the rectangle.
workplane = cq.Workplane('XY')

# Define the rectangular base with specified dimensions.
length = 0.66788
width = 0.75

# Center the rectangle in the workplane.
rectangle = workplane.rect(length, width, centered=True)

# Extrude the rectangle to the specified height.
extusion_height = 0.32847
object = rectangle.extrude(extusion_height)

# Finalize the 3D CAD object as an extruded rectangle and export as STL.
object.val().exportStl("Const.stl")