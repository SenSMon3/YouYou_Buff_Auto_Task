import {act} from "react";
import {createRoot} from "react-dom/client";
import axios from "axios";
import Config from "./page/Config";

jest.mock("axios", () => ({get: jest.fn(), post: jest.fn()}));

let root, node;
beforeEach(() => {
    node = document.createElement("div");
    document.body.appendChild(node);
    root = createRoot(node);
});

afterEach(async () => {
    await act(async () => root.unmount());
    node.remove();
});

test("the settings form only submits the interval", async () => {
    axios.get.mockResolvedValue({data: {data: {taskTime: 17, tokenConfigured: true}}});
    axios.post.mockResolvedValue({data: {code: 200}});
    await act(async () => root.render(<Config />));
    expect(node.querySelectorAll("input")).toHaveLength(1);
    expect(node.querySelector("#interval").value).toBe("17");
    await act(async () => node.querySelector("button.ant-btn-primary").click());
    expect(axios.post).toHaveBeenCalledWith(expect.stringContaining("/add/baseInfo"),
        {taskTime: 17}, expect.anything());
});

test("an older service cannot fill the form with account data", async () => {
    axios.get.mockResolvedValue({data: {data: {taskTime: 12, token: "legacy"}}});
    await act(async () => root.render(<Config />));
    expect(node.querySelector('[role="alert"]')).toBeTruthy();
    expect(node.textContent).not.toContain("legacy");
    expect(node.querySelector("#interval").disabled).toBe(true);
    expect(node.querySelector("button.ant-btn-primary").disabled).toBe(true);
});
