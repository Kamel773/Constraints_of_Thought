import cadquery as cq

# Define the star points
star_points = [
    (0, 0.07722659),
    (0.01489577, 0.03904715),
    (0.07129721, 0.03904715),
    (0.01778815, 0.01070181),
    (0.05105054, -0.0378901),
    (0, -0.0083879),
    (-0.0539429, -0.03470857),
    (-0.02183747, 0.006074),
    (-0.07071871, 0.02429601),
    (-0.01865585, 0.036444),
    (0.0, 0.0772265)  # Closing the shape
]

# Create the 2D profile of the star
star_wire = (
    cq.Workplane("XY")
      .polyline(star_points)
      .close()
)

# Extrude the 2D star profile
star_3d = star_wire.extrude(0.0634998086654784)

# Get the shape for scaling
star_shape = star_3d.val()

# Scaling (using OCP directly, not CadQuery API)
from OCP.gp import gp_Pnt
from OCP.BRepBuilderAPI import BRepBuilderAPI_Transform
from OCP.gp import gp_Trsf

def scale_shape(shape, scale_factor, center=(0,0,0)):
    trsf = gp_Trsf()
    trsf.SetScale(gp_Pnt(*center), scale_factor)
    builder = BRepBuilderAPI_Transform(shape.wrapped, trsf, True)  # use .wrapped attribute
    return cq.Shape(builder.Shape())  # wrap the OCP shape into a CadQuery Shape

star_scaled = scale_shape(star_shape, 9.711714302145034)

# Export as STL (call exportStl on the Shape object directly, not with .val())
star_scaled.exportStl("CoT_RS.stl")
