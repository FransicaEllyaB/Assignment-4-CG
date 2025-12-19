from engine.math_utils import Vector3

def lerp(start, end, t):
    return start + (end - start) * t

def catmull_rom(p0, p1, p2, p3, t):
    t2 = t * t
    t3 = t2 * t

    b0 = -t + 2*t2 - t3
    b1 = 2 - 5*t2 + 3*t3
    b2 = t + 4*t2 - 3*t3
    b3 = -t2 + t3

    return (p0 * b0 + p1 * b1 + p2 * b2 + p3 * b3) * 0.5

def wrap_angle(a):
    """
    Wrap angle to range [-180, 180]
    """
    while a > 180:
        a -= 360
    while a < -180:
        a += 360
    return a

def shortest_path_lerp(a, b, t):
    """
    Linear interpolation between angles using shortest path
    """
    delta = b - a
    delta = wrap_angle(delta)
    return a + delta * t

def shortest_path_lerp_vec(v1, v2, t):
    return Vector3(
        shortest_path_lerp(v1.x, v2.x, t),
        shortest_path_lerp(v1.y, v2.y, t),
        shortest_path_lerp(v1.z, v2.z, t),
    )

def wrap_relative(p, reference):
    return Vector3(
        reference.x + wrap_angle(p.x - reference.x),
        reference.y + wrap_angle(p.y - reference.y),
        reference.z + wrap_angle(p.z - reference.z),
    )


def interpolate_pose(pose1, pose2, t, method="linear", prev_pose=None, next_pose=None):
    interpolated_pose = {}

    for joint in pose1:
        if joint not in pose2:
            continue

        r1 = pose1[joint]
        r2 = pose2[joint]

        # --- angle wrapping untuk shortest path ---
        r2_wrapped = wrap_relative(r2, r1)

        if (
            method == "spline"
            and prev_pose is not None
            and next_pose is not None
            and joint in prev_pose
            and joint in next_pose
        ):
            r0 = wrap_relative(prev_pose[joint], r1)
            r3 = wrap_relative(next_pose[joint], r1)

            result = catmull_rom(r0, r1, r2_wrapped, r3, t)
        else:
            result = shortest_path_lerp_vec(r1, r2_wrapped, t)

        interpolated_pose[joint] = result

    return interpolated_pose
