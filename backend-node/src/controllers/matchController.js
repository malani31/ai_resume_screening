
import axios from "axios";

export const matchResume = async (req, res) => {
  try {
    const { resume, job } = req.body;
    const response = await axios.post("http://ai-service:5001/match", { resume, job });
    res.json({ success: true, score: response.data.match_score });
  } catch (err) {
    res.status(500).json({ success: false, message: err.message });
  }
};
