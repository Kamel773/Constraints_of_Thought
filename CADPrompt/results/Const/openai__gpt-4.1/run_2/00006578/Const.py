import cadquery as cq

# Parameters
length = 1.5
width = 1.02857
height = 0.17143
hole_diameter = 0.095635
hole_offset_x = 0.263507
hole_offset_y = 0.219429

# Create the rectangular prism base
base = cq.Workplane("XY").box(length, width, height)

# Calculate the (x, y) centers for the four holes (all on the top face)
hole_centers = [
    # Top-left (min x, max y)
    (-(length/2) + hole_offset_x,  (width/2) - hole_offset_y),
    # Top-right (max x, max y)
    ( (length/2) - hole_offset_x,  (width/2) - hole_offset_y),
    # Bottom-left (min x, min y)
    (-(length/2) + hole_offset_x, -(width/2) + hole_offset_y),
    # Bottom-right (max x, min y)
    ( (length/2) - hole_offset_x, -(width/2) + hole_offset_y)
]

# Make the holes through the plate from the top face
def add_holes(obj, centers, hole_diameter, height):
    for (x, y) in centers:
        # Fixed: use centerOption="center" (default), or remove the argument
        obj = obj.faces(">Z").workplane().pushPoints([(x, y)]).hole(hole_diameter, height)
    return obj

result = add_holes(base, hole_centers, hole_diameter, height)

# Export as STL
result.val().exportStl("Const.stl")