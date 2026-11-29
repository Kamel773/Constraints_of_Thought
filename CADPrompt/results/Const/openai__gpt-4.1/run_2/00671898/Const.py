import cadquery as cq

# Step 1: Define parameters
define_params = {
    'base_length': 0.676776,
    'base_width': 0.20312
}
base_length = define_params['base_length']
base_width = define_params['base_width']

# Step 2-4: Assign all critical points (coordinates)
# The X-coordinates of the peaks and troughs are spaced along the base so that triangles are contiguous and bases are connected.
# We'll proportionally assign the x-coordinates. Let's pick partition ratios that keep the central triangle equilateral and side triangles scalene, but ensure all bases are connected.
# The only fixed x-positions are x0=0 and x6=base_length. We'll interpolate the rest.

# For 3 mountains, let’s assign approximate partitions along the base:
# Let’s try roughly equal base widths for each triangle, but with the side triangles slightly narrower to ensure the center triangle is equilateral.
# We'll assign the following fractions of base_length to each segment (sum to 1):
#   - left base to first peak:      s1 = 0.18
#   - first peak to first trough:   s2 = 0.13
#   - first trough to center peak:  s3 = 0.17
#   - center peak to second trough: s4 = 0.17
#   - second trough to third peak:  s5 = 0.18
#   - third peak to right base:     s6 = 0.17

s1 = 0.18
s2 = 0.13
s3 = 0.17
s4 = 0.17
s5 = 0.18
s6 = 0.17

# Ensure they sum to 1
_s_sum = s1+s2+s3+s4+s5+s6
s1 /= _s_sum
s2 /= _s_sum
s3 /= _s_sum
s4 /= _s_sum
s5 /= _s_sum
s6 /= _s_sum

x0 = 0
x1 = x0 + s1*base_length
x2 = x1 + s2*base_length
x3 = x2 + s3*base_length
x4 = x3 + s4*base_length
x5 = x4 + s5*base_length
x6 = base_length

y0 = 0
# Provided peak and trough heights:
y1 = 0.102138   # first peak
y2 = 0.059507   # first trough
y3 = 0.135891   # center (equilateral) peak
y4 = 0.05773    # second trough
y5 = 0.089704   # third peak
y6 = 0          # right base

# Step 5: Construct the profile as a closed 2D polyline
profile_pts = [
    (x0, y0),      # Left base
    (x1, y1),      # First peak
    (x2, y2),      # First trough
    (x3, y3),      # Center peak
    (x4, y4),      # Second trough
    (x5, y5),      # Third peak
    (x6, y6)       # Right base
]

# Step 6: Extrude the profile along Z
thickness = 0.75
result = (
    cq.Workplane("XY")
    .polyline(profile_pts)
    .close()
    .extrude(thickness)
)

# Step 7: Translate along the X-axis
x_translate = -0.349931
final_obj = result.translate((x_translate, 0, 0))

# Export
final_obj.val().exportStl("Const.stl")