import cadquery as cq

R_main = 0.489821
R_cut = 0.319623
center_offset = 0.260308
extrude_height = 0.006808

center1 = (-center_offset/2, 0)
center2 = (center_offset/2, 0)

def make_overlapping_circles(wp, r, c1, c2):
    return (
        wp.moveTo(c1[0], c1[1]).circle(r)
          .moveTo(c2[0], c2[1]).circle(r)
    )

main_2d = make_overlapping_circles(cq.Workplane('XY'), R_main, center1, center2)
cutouts_2d = make_overlapping_circles(cq.Workplane('XY'), R_cut, center1, center2)

main = main_2d.union()
cutouts = cutouts_2d.union()

profile = main.cut(cutouts)

result = profile.extrude(extrude_height)

result.val().exportStl("MCTS_with_Const.stl")
