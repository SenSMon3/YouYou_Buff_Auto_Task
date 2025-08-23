import {Button, Flex, Input, InputNumber, message, Modal, Space} from "antd";
import {Header} from "antd/es/layout/layout";
import {useEffect, useState} from "react";
import axios from "axios";
import {baseUrl} from "../Constans";


function Config(){
    const [isModalOpen, setIsModalOpen] = useState(false);
    const [inputValue, setInputValue] = useState('');

    const [token, setToken] = useState('');
    const [taskTime, setTaskTime] = useState(10);
    const [isTokenGoods, setIsTokenGoods] = useState(true);
    const [messageApi, contextHolder] = message.useMessage();

    const [isLoading, setIsLoading] = useState(false);

    const handleChange = (e) => {
        setInputValue(e.target.value);
    };

    const showModal = () => {
        setIsModalOpen(true);
    };

    const handleOk = async () => {
        if (inputValue.length ===0) {
            messageApi.error('请输入Token').then(r =>"请输入Token" )
            return
        }
        setIsLoading(true);
        try {
            const postData={
                "token":inputValue,
                "taskTime":taskTime
            }
            const response = await axios.post(baseUrl+'/add/baseInfo',postData);
            if (response.data.code===200){
                messageApi.success('数据获取成功');
                await fetchData()
            }else {
                messageApi.error(response.data.msg);
            }
            setInputValue('')
            setIsLoading(false);
            setIsModalOpen(false);
        } catch (error) {
            messageApi.error('数据获取失败');
            messageApi.error('请求出错:', error);
        } finally {
            setIsLoading(false);
        }

    };


    const handleCancel = () => {
        setIsModalOpen(false);
    };

    const fetchData = async () => {
        try {
            // 发起 GET 请求
            const response = await axios.get(baseUrl+'/get/baseInfo');
            const data= response.data.data
            setToken(data.token)
            setTaskTime(data.taskTime)
            setIsTokenGoods(data.isTokenNormal)
            console.log(data)
            message.success('数据获取成功');
        } catch (error) {
            message.error('数据获取失败');
            console.error('请求出错:', error);
        } finally {

        }
    };

    useEffect(() => {
        fetchData();
    }, []); // 空依赖数组确保 useEffect 只在组件挂载时执行一次



    return(

        <Flex vertical={true} style={{backgroundColor: '#fff', borderRadius: 10,paddingLeft:'12px',paddingRight:'12px',height:'100%'}}>
            <Modal title="修改信息" open={isModalOpen} onOk={handleOk} onCancel={handleCancel} confirmLoading={isLoading}>
                <Flex align={'center'}>
                    <div>Token:</div>
                    <Input  style={{marginTop:'20px',marginBottom:'20px'}} placeholder="请输入Token" value={inputValue}
                            onChange={handleChange}/>
                </Flex>
                <Flex align={'center'}>
                    <div>任务时间:</div>
                    <InputNumber
                        min="5"
                        step="1"
                        value={taskTime}
                        onChange={value => {
                            setTaskTime(value)
                        }}
                    />
                </Flex>

            </Modal>
            {contextHolder}
            <Flex justify={'center'}>
                <h1 style={{fontSize: '28px'}}>配置信息</h1>
            </Flex>
            <Button style={{marginLeft:'4px',width:'100px',marginBottom:'20px'}} onClick={showModal}>修改</Button>
            <Flex >
                <div style={{fontSize: '28px', fontWeight: 'bold'}}>Token</div>
                <div style={{fontSize: '24px',marginLeft:'20px',color:isTokenGoods?'#00f':"#f00"}}>{isTokenGoods?"正常":"失效"}</div>

            </Flex>
            <Flex wrap>
                <div style={{
                    fontSize: '20px',
                    wordBreak: 'break-all', // 允许在单词内换行
                   }}>{token}</div>
            </Flex>

            <Flex align={'flex-end'} style={{marginTop: '30px'}}>
                <div style={{fontSize: '28px', fontWeight: 'bold'}}>任务时间({taskTime}分钟)</div>
            </Flex>
        </Flex>

    )
}


export default Config