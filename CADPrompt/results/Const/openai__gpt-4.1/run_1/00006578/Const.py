import cadquery as cq

# Parameters
length = 1.5
width = 1.02857
height = 0.17143
hole_diameter = 0.095635
inset_x = 0.263507
inset_y = 0.219429

# Create base rectangular prism (origin at (0,0,0))
base = cq.Workplane("XY").box(length, width, height)

# Compute hole centers (all on top face at z = height/2)
hole_centers = [
    ( -length/2 + inset_x,  width/2 - inset_y),  # Top-left (min x, max y)
    (  length/2 - inset_x,  width/2 - inset_y),  # Top-right (max x, max y)
    ( -length/2 + inset_x, -width/2 + inset_y),  # Bottom-left (min x, min y)
    (  length/2 - inset_x, -width/2 + inset_y),  # Bottom-right (max x, min y)
]

# Drill holes through the top face at the specified locations
result = (
    base.faces("+Z")
        .workplane(centerOption="CenterOfBoundBox")  # Corrected centerOption
        .pushPoints(hole_centers)
        .hole(hole_diameter, height)
)

# Export
result.val().exportStl("Const.stl")