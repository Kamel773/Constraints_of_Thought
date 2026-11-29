import cadquery as cq

diameter = 0.374906
height = 0.1875

# Circle parameters
circle_center = (diameter/2, diameter*2 - 0.187124)
circle_radius = diameter/2

# Polygon points
poly_p0 = (0, 0)
poly_p1 = (0, diameter)
poly_p2 = ((diameter*0.7) + 0.01883 - 0.0001, diameter)

# Make the 2D heart profile
# First construct the polygon as a wire
polygon_wire = (
    cq.Workplane("XY")
    .polyline([poly_p0, poly_p1, poly_p2])
    .close()
    .wire()
)

# Construct the circle as a wire
circle_wire = (
    cq.Workplane("XY")
    .moveTo(*circle_center)
    .circle(circle_radius)
    .wire()
)

# Combine the wires into a face
# In CadQuery, after adding wires, use .close() then .consolidateWires(), then .toPending() to collect wires, then use .add() and .close(). Usually, to make a face from wires, use .add(polygon_wire.val()).add(circle_wire.val()).close().hull() or directly .add(polygon_wire.val()).add(circle_wire.val()).consolidateWires().close(). Each CadQuery version varies, but generally, the correct method to create a face from wires is to use .add() then .consolidateWires() and then .close(). 
# However, the method .face() does not exist. To create a face from the wires, use .add() then .consolidateWires() and then .close().
# The simplest way is to use .add() on a blank Workplane, and then use .close() to close the profile.

heart_2d = (
    cq.Workplane("XY")
    .add(polygon_wire.val())
    .add(circle_wire.val())
    .consolidateWires()
    .close()
)

# Extrude to 3D
heart_3d = heart_2d.extrude(height)

# Center vertically along Z
heart_3d = heart_3d.translate((0, 0, -height/2))

# Export
heart_3d.val().exportStl("CoT.stl")
