import unittest
from studio_gate import decide
GOOD={"video":{"width":1080,"height":1920,"fps":60,"frames":480,"duration":8.0},"audio":{"present":True,"duration":8.0,"lufs":-14.8,"true_peak":-2.2},"decode":True,"sha256":"abc","black_intervals":[],"motion_warnings":[]}
REVIEW={"maker":"Codex","reviewer":"Raphael","asset_sha256":"abc","scores":{"story":19,"art":18,"motion":18,"sound":18,"edit":18},"compared_to":"Claude de-5phut-30s","improvements":["Cảnh có điểm nhìn duy nhất","Hành động có lấy đà","Nhạc né đúng va chạm"],"remaining_issue":"cạnh áo hơi cứng","no_blockers":True,"watch_full":True,"listen_full":True,"storyboard_approved":True,"motion_warnings_resolved":True,"owner_approved_sha256":"abc"}
class Tests(unittest.TestCase):
 def test_ready(self): self.assertEqual(decide(GOOD,REVIEW)["status"],"READY_FOR_OWNER_APPROVED_RELEASE")
 def test_low_resolution_blocks(self):
  r={**GOOD,"video":{**GOOD["video"],"width":540,"height":960,"fps":30}}
  self.assertEqual(decide(r,REVIEW)["status"],"BLOCK")
 def test_stale_approval(self): self.assertEqual(decide(GOOD,{**REVIEW,"owner_approved_sha256":"old"})["status"],"CHỜ CHỦ DUYỆT")
 def test_self_qc_rejected(self): self.assertEqual(decide(GOOD,{**REVIEW,"reviewer":"Codex"})["status"],"BLOCK")
 def test_no_audio_listen(self): self.assertEqual(decide(GOOD,{**REVIEW,"listen_full":False})["status"],"BLOCK")
 def test_88_no_release(self):
  self.assertEqual(decide(GOOD,{**REVIEW,"scores":{"story":18,"art":18,"motion":17,"sound":17,"edit":18}})["status"],"BLOCK")
 def test_decode_failure(self): self.assertEqual(decide({**GOOD,"decode":False},REVIEW)["status"],"BLOCK")
 def test_black_does_not_pass(self): self.assertEqual(decide({**GOOD,"black_intervals":[{"start":1,"end":1.2}]},REVIEW)["status"],"BLOCK")
 def test_sha_mismatch(self): self.assertEqual(decide(GOOD,{**REVIEW,"asset_sha256":"wrong"})["status"],"BLOCK")
if __name__=="__main__":unittest.main()
