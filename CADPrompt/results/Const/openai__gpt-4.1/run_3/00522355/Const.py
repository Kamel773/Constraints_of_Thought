import cadquery as cq

# Parameters
outer_diameter = 0.533654
height = 0.75
wall_thickness = 0.017308
inner_diameter = outer_diameter - 2 * wall_thickness

plate_diameter = outer_diameter
# Minimal plate thickness for closure (arbitrary, but small and manufacturable)
plate_thickness = 0.005

hole_diameter = 0.090144
hole_depth = 0.034616

# Step 1: Create hollow cylinder (main body)
outer_cyl = cq.Workplane("XY").circle(outer_diameter/2).circle(inner_diameter/2).extrude(height)

# Step 2: Create bottom plate, then union with main body
bottom_plate = (
    cq.Workplane("XY")
    .circle(plate_diameter/2)
    .circle(inner_diameter/2)
    .extrude(plate_thickness)
)

# Move bottom plate to z=0 (bottom of cylinder)
# The cylinder is extruded from z=0 upwards, so plate sits at base
solid = outer_cyl.union(bottom_plate)

# Step 3: Cut tiny hole in the center of bottom plate, through plate and into body (to hole_depth)
hole_pos_z = plate_thickness/2  # start hole at top face of plate
solid = solid.faces("<Z").workplane(centerOption="CenterOfMass").hole(hole_diameter, depth=hole_depth)

# Export
solid.val().exportStl("Const.stl")