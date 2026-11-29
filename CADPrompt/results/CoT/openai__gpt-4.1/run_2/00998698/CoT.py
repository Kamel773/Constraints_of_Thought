import cadquery as cq

# Step 1: Create the base rectangle
def make_octagon_with_hex_ends():
    length = 0.5
    width = 0.433013
    thickness = 0.125
    cut_size = 0.0625  # Length of the triangle leg to cut from each corner

    # Start with rectangle and immediately extrude to get a solid
    result = cq.Workplane("XY").rect(length, width).extrude(thickness)

    # Step 2: Cut right-angle triangles at each corner to make an octagon
    corners = [
        ( length/2,  width/2),
        (-length/2,  width/2),
        (-length/2, -width/2),
        ( length/2, -width/2)
    ]
    for (x, y) in corners:
        # Each triangle is a right triangle with legs along the rectangle sides
        tri_2d = (
            cq.Workplane("XY")
            .moveTo(x, y)
            .polyline([
                (0, 0),
                (-cut_size if x>0 else cut_size, 0),
                (0, -cut_size if y>0 else cut_size)
            ])
            .close()
        )
        # Extrude each triangle downward (must be a solid for cut)
        tri_solid = tri_2d.extrude(thickness + 0.01, both=False)  # ensure through cut
        result = result.cut(tri_solid)

    # Step 3: Place two large hexagons on opposite ends
    hex_diameter = 0.5
    hex_radius = hex_diameter / 2
    hex_height = 0.75

    # Calculate short axis of the octagon to place hexagons centered on ends
    end_offset = (length/2)

    # Place hexagons at the +X and -X ends, centered on the top face
    for direction in [+1, -1]:
        hex_center_x = direction * end_offset
        hex_center_y = 0
        hex_prism = (
            cq.Workplane("XY")
            .moveTo(hex_center_x, hex_center_y)
            .polygon(6, hex_diameter)
            .extrude(hex_height)
        )
        # Attach hex column to the top face of the surface
        hex_prism = hex_prism.translate((0, 0, thickness))
        result = result.union(hex_prism)
    
    return result

result = make_octagon_with_hex_ends()
result.val().exportStl("CoT.stl")
