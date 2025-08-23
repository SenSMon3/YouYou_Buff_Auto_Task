import {Button, Flex, Form, Input, InputNumber, message, Modal, Popconfirm, Space, Table} from "antd";

import {useEffect, useState} from "react";
import axios from "axios";
import {baseUrl} from "../Constans";




function GoodsModel(){


    const delectData = async (item) => {
        setIsLoading(true);
        try {
            // const postData = {
            //     paintSeed:item.paintSeed,
            //     templateId:item.templateId,
            // };
            const id=item.id
            const response = await axios.post(baseUrl+'/delete/site/goods',id);
            setIsModalOpen(false);
        } catch (error) {
        } finally {
            setIsLoading(false);
        }

    };


    const columns = [
        {
            title: 'gameId',
            dataIndex: 'gameId',
            key: 'gameId',
        },
        {
            title: 'listSortType',
            dataIndex: 'listSortType',
            key: 'listSortType',
        },
        {
            title: 'listType',
            dataIndex: 'listType',
            key: 'listType',
        },
        {
            title: 'paintSeed',
            dataIndex: 'paintSeed',
            key: 'paintSeed',
        },
        {
            title: 'sortType',
            dataIndex: 'sortType',
            key: 'sortType',
        },
        {
            title: 'templateId',
            dataIndex: 'templateId',
            key: 'templateId',
        },
        {
            title: '磨损',
            dataIndex: 'abrade',
            key: 'abrade',
        },
        {
            title: '备注',
            dataIndex: 'remark',
            key: 'remark',
        },
        {
            title: '操作',
            key: 'action',
            render: (_, record) => (
                <Space size="middle">
                    <Popconfirm
                        title="确定删除此模版？"
                        onConfirm={event => {
                            console.log(record)
                            delectData(record).then(r =>
                                fetchData()
                            )
                        }}
                        okText="确定"
                        cancelText="否"
                    >
                        <Button danger>删除</Button>
                    </Popconfirm>
                </Space>
            ),
        },
    ];
    const [dataSource, setDataSource] = useState([]);
    const [isModalOpen, setIsModalOpen] = useState(false);
    const [isLoading, setIsLoading] = useState(false);

    const postData = async (datas) => {
        setIsLoading(true);
        try {
            const response = await axios.post(baseUrl+'/add/site/goods',datas);
            setIsModalOpen(false);
            fetchData();
        } catch (error) {
        } finally {
            setIsLoading(false);
        }

    };

    const onFinish = (values: any) => {
        postData(values).then(r =>"" )
        console.log('Received values of form: ', values.gameId);
    };



    const fetchData = async () => {
        try {
            // 发起 GET 请求
            const response = await axios.get(baseUrl+'/get/site/goods');
            const data= response.data.data
            setDataSource(data)
            console.log(data)
        } catch (error) {
            console.error('请求出错:', error);
        } finally {

        }
    };

    useEffect(() => {
        fetchData();
    }, []); // 空依赖数组确保 useEffect 只在组件挂载时执行一次

    return(
        <Flex vertical={true} style={{backgroundColor: '#fff', borderRadius: 10,paddingLeft:'12px',paddingRight:'12px',height:'100%'}}>
            <Modal footer={null}  open={isModalOpen} onCancel={e => {
                setIsModalOpen(false)
            }}>
                <Form
                    style={{marginTop:'30px'}}
                    name="basic"
                    initialValues={{ remember: true }}
                    onFinish={onFinish}
                    // onFinishFailed={onFinishFailed}
                    autoComplete="off"
                >
                    <Form.Item
                        label="gameId"
                        name="gameId"
                        rules={[{ required: true, message: 'Please input your gameId!' }]}
                        initialValue={"730"}
                        >
                        <Input />
                    </Form.Item>
                    <Form.Item
                        label="listSortType"
                        name="listSortType"
                        rules={[{ required: true, message: 'Please input your listSortType!' }]}
                        initialValue={"1"}
                    >
                        <Input  />
                    </Form.Item>
                    <Form.Item
                        label="listType"
                        name="listType"
                        rules={[{ required: true, message: 'Please input your listType!' }]}
                        initialValue={"10"}
                    >
                        <Input  />
                    </Form.Item>
                    <Form.Item
                        label="paintSeed"
                        name="paintSeed"
                        rules={[{ required: true, message: 'Please input your paintSeed!' }]}
                    >
                        <Input />
                    </Form.Item>
                    <Form.Item
                        label="sortType"
                        name="sortType"
                        rules={[{ required: true, message: 'Please input your sortType!' }]}
                    >
                        <Input />
                    </Form.Item>
                    <Form.Item
                        label="templateId"
                        name="templateId"
                        rules={[{ required: true, message: 'Please input your templateId!' }]}
                    >
                        <Input />
                    </Form.Item>
                    <Form.Item
                        label="磨损"
                        name="abrade"
                        rules={[{ required: true, message: 'Please input your abrade!' }]}
                    >
                        <InputNumber
                            style={{width:'100%'}}
                            defaultValue="0"
                            min="0"
                            max="4"
                            step="0.0001"
                            />
                    </Form.Item>
                    <Form.Item
                        label="备注"
                        name="remark"
                        rules={[{ required: false, message: 'Please input your remark!' }]}
                    >
                        <Input />
                    </Form.Item>


                    <Form.Item>
                        <Button  loading={isLoading} type="primary" block htmlType="submit">提交</Button>
                    </Form.Item>
                </Form>
            </Modal>

            <Flex justify={'center'}>
                <h1 style={{fontSize: '28px'}}>商品模版</h1>
            </Flex>

            <Flex>
                <Button type="primary" onClick={event => {
                    setIsModalOpen(true)
                }}>新增</Button>
            </Flex>

            <Table style={{marginTop:'20px'}} dataSource={dataSource} columns={columns}  scroll={{ y: 500 }}
                   >

            </Table>


        </Flex>
    )
}


export default GoodsModel