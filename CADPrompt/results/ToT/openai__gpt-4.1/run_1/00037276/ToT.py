import cadquery as cq
import math

def bike_chain():
    # Given dimensions
    D_large = 0.485133   # diameter of large circle
    D_small = 0.157385   # diameter of small circle
    L_total = 0.993343   # total length
    width = 0.243343     # extrusion width

    R_large = D_large / 2
    R_small = D_small / 2

    # Distance between centers: total length - sum of radii
    sep = L_total - (R_large + R_small)

    # Center positions
    center1 = cq.Vector(0, 0)
    center2 = cq.Vector(sep, 0)

    # Find external tangent points
    # Angle to tangent: theta = arccos((R1 - R2) / d)
    d = sep
    theta = math.acos((R_large - R_small) / d)

    # Tangent points on the left (large) circle
    x1a = R_large * math.cos(theta)
    y1a = R_large * math.sin(theta)
    x1b = x1a
    y1b = -y1a

    # Tangent points on the right (small) circle
    x2a = sep - R_small * math.cos(theta)
    y2a = R_small * math.sin(theta)
    x2b = x2a
    y2b = -y2a

    # Construct the wire polygon
    pts = [
        (x1a, y1a),
        (x2a, y2a),
        (x2b, y2b),
        (x1b, y1b),
    ]

    # Build the shape
    result = (
        cq.Workplane("XY")
        .moveTo(x1a, y1a)
        .radiusArc((x1b, y1b), -R_large)
        .lineTo(x2b, y2b)
        .radiusArc((x2a, y2a), -R_small)
        .close()
        .extrude(width)
    )
    return result

# Generate and export STL
obj = bike_chain()
obj.val().exportStl("ToT.stl")