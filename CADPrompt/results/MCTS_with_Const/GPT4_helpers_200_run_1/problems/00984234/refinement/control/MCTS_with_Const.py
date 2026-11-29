import cadquery as cq
length = 0.982759
width = 0.124138
extrude_height = 0.827586
cut_length = 0.444828
cut_width = width

def make_profile():
    # Create the main rectangle as a 2D sketch
    wp = cq.Workplane("XY")
    # Draw the main rectangle
    profile = wp.rect(length, width)
    # Draw left cutout rectangle at bottom left corner
    profile = profile.pushPoints([(-(length/2)+(cut_length/2), -(width/2)+(cut_width/2))]).rect(cut_length, cut_width)
    # Draw right cutout rectangle at bottom right corner
    profile = profile.pushPoints([((length/2)-(cut_length/2), -(width/2)+(cut_width/2))]).rect(cut_length, cut_width)
    # Use each() to cut the two rectangles from the main profile
    # The first wire is the main rectangle, the next two are the cutouts
    # Extrude with holes (cutouts)
    solid = profile.extrude(extrude_height)
    return solid

result = make_profile().translate((0, 0, 0.077586))
result.val().exportStl("MCTS_with_Const.stl")
