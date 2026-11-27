import pytest
import game.vr_grab as mod

CASES = [
    ("hand_pose_backtrack", (1,)),
    ("grab_velocity_inherit", (1,)),
    ("two_hand_ownership", (1,)),
    ("haptic_event_merge", (1,)),
    ("scene_switch_release", (1,)),
    ("grab_pose_calib", (1,)),
    ("load_vr_hand", (1,)),
    ("detect_grab", (1,)),
    ("attach_object", (1,)),
    ("present_hand", (1,)),
    ("validate_hand", (1,)),
    ("metrics_hand", (1,)),
    ("audit_hand", (1,)),
    ("fallback_hand", (1,)),
    ("determinism_hand", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
