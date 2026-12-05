import request from '@/utils/request' //request就是service

/** 分页模糊查询列表 */
export function getLabPageList(params) {
  return request({
    url: '/api/lab/list',
    method: 'get',
    params
  })
}

/* 
根据ID查询实验室详情
 @param {Number} lab_id 实验室ID
 @returns {Promise} Promise对象
*/
export function getLab(lab_id) {
  return request({
    url: `/api/lab/${lab_id}`,
    method: 'get'
  })
}

/** 新增 */
export function createLabApi(data) {
  return request({
    url: '/api/lab',
    method: 'post',
    data
  })
}

/** 更新 */
export function updateLabApi(labId, data) {
  return request({
    url: `/api/lab/${labId}`, // f"xxx/${labId}"
    method: 'put',
    data
  })
}

/** 删除 */
export function deleteLabApi(labId) {
  return request({
    url: `/api/lab/${labId}`, // f"xxx/${labId}"
    method: 'delete'
  })
}
