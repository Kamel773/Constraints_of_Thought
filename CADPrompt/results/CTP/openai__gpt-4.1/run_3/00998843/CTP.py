import cadquery as cq

# Parameters
def main():
    base_length = 0.5
    base_width = 0.75
    base_height = 0.15
    top_length = 0.5
    top_width = 0.35
    top_height = 0.15
    hole_diameter = 0.2

    # Base
    base = cq.Workplane('XY').rect(base_length, base_width).extrude(base_height)

    # Top location (centered in X, shifted in Y)
    top_y = -(base_width / 2) + (top_width / 2)

    top = base.faces('>Z').workplane(centerOption='CenterOfMass').transformed(offset=(0, top_y)).rect(top_length, top_width).extrude(top_height)

    # Cut hole through both base and top
    hole_center = (0, top_y)
    # Identify the topmost face (should be single and planar)
    face_sel = top.faces('>Z')
    solids = face_sel.workplane(centerOption='CenterOfMass').center(*hole_center).hole(hole_diameter, base_height + top_height)

    # Center the part at the origin
    bb = solids.val().BoundingBox()
    cx = (bb.xmax + bb.xmin) / 2
    cy = (bb.ymax + bb.ymin) / 2
    cz = (bb.zmax + bb.zmin) / 2
    result = solids.translate((-cx, -cy, -cz))

    result.val().exportStl('CTP.stl')

if __name__ == "__main__":
    main()