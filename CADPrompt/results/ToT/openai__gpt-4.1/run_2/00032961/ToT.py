import cadquery as cq

# Parameters
length = 1.49973      # Rectangle length
width = 0.16071       # Rectangle width
thickness = 0.05357   # Extrusion height
hole_dia = 0.080357   # Diameter of the holes
radius = width / 2    # Semi-circular ends

# Start with rectangle
plate = (
    cq.Workplane('XY')
    .rect(length, width)
    .extrude(thickness)
)
# Add semi-circular ends
# Left end
plate = (
    plate.union(
        cq.Workplane('XY').center(-length/2, 0)
        .circle(radius)
        .extrude(thickness)
    )
)
# Right end
plate = (
    plate.union(
        cq.Workplane('XY').center(length/2, 0)
        .circle(radius)
        .extrude(thickness)
    )
)

# Add holes near the center of each semi-circular end
plate = (
    plate.faces('>Z')
    .workplane()
    .pushPoints([(-length/2, 0), (length/2, 0)])
    .hole(hole_dia)
)

# Export as STL
plate.val().exportStl("ToT.stl")