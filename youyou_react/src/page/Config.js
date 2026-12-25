import {Button, Card, InputNumber, Space, message} from "antd";
import {useEffect, useState} from "react";
import axios from "axios";
import {baseUrl} from "../Constans";

function Config() {
    const [minutes, setMinutes] = useState(10);
    const [configured, setConfigured] = useState(null);
    const [saving, setSaving] = useState(false);
    const [failed, setFailed] = useState(false);
    const [api, holder] = message.useMessage();

    useEffect(() => {
        const abort = new AbortController();
        axios.get(baseUrl + "/get/baseInfo", {signal: abort.signal, timeout: 8000})
            .then(({data}) => {
                if (abort.signal.aborted) return;
                if (typeof data.data?.tokenConfigured !== "boolean") {
                    throw new Error("Incompatible settings API");
                }
                setConfigured(data.data.tokenConfigured);
                setMinutes(data.data.taskTime);
            })
            .catch(() => { if (!abort.signal.aborted) setFailed(true); });
        return () => abort.abort();
    }, []);

    async function save() {
        if (!Number.isSafeInteger(minutes) || minutes < 1) {
            api.error("请输入大于零的整数分钟数。");
            return;
        }
        setSaving(true);
        try {
            await axios.post(baseUrl + "/add/baseInfo", {taskTime: minutes}, {timeout: 8000});
            api.success("已保存，下次检查后生效。");
        } catch {
            api.error("保存失败，请检查本地服务。");
        } finally {
            setSaving(false);
        }
    }

    return (
        <Card title="检查间隔">
            {holder}
            {failed ? <p role="alert">读不到配置。请启动新版 yy_fast.py，再刷新页面。</p> :
                <p role="status">
                    {configured === null ? "正在读取配置…" : configured ?
                        "本地已设置 YY_TOKEN。任务运行时才会检查登录状态。" :
                        "本地还没设置 YY_TOKEN。可以先整理商品，启动任务前再设置。"}
                </p>}
            <Space wrap>
                <label htmlFor="interval">每隔</label>
                <InputNumber id="interval" min={1} precision={0} value={minutes}
                             disabled={saving || configured === null} onChange={setMinutes}/>
                <span>分钟检查一次</span>
                <Button type="primary" disabled={configured === null} loading={saving} onClick={save}>保存</Button>
            </Space>
        </Card>
    );
}

export default Config;
