import cadquery as cq

# Step 1: Define right triangle in ZX plane (base=0.75, height=0.75)
# The ZX plane is achieved by working on the YZ plane and rotating, or by directly sketching in the ZX and extruding along Y
# The triangle is defined in ZX with points: (0,0), (0.75,0), (0,0.75)
triangle_profile = (
    cq.Workplane("ZX")
    .polyline([(0, 0), (0.75, 0), (0, 0.75)])
    .close()
)

# Step 2: Extrude triangle along Y axis by 0.03 units to make a prism
prism = triangle_profile.extrude(0.03)

# Step 3: Center prism along Y axis (its center should be at Y=0)
# The extrusion is along +Y by default, so the prism runs from Y=0 to Y=0.03
# To center, translate by -0.03/2 = -0.015 units along Y
prism = prism.translate((0, -0.015, 0))

# Export as STL
prism.val().exportStl("Const.stl")