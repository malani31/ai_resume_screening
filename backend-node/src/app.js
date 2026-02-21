
import express from "express";
import matchRoutes from "./routes/matchRoutes.js";

const app = express();
app.use(express.json());
app.use("/api", matchRoutes);

app.listen(5000, () => console.log("Server running on 5000"));
