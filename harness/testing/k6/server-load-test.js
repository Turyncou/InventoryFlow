import http from 'k6/http';
import { check, sleep } from 'k6';
import { Rate } from 'k6/metrics';

const baseUrl = (__ENV.BASE_URL || 'http://host.docker.internal:18080').replace(/\/$/, '');
const profile = __ENV.K6_PROFILE || 'smoke';
const workflowErrors = new Rate('workflow_errors');

const profileScenarios = {
    smoke: {
        inventory: { executor: 'constant-vus', vus: 1, duration: '5s', exec: 'readInventory' },
        order: { executor: 'shared-iterations', vus: 1, iterations: 3, startTime: '1s', exec: 'createOrder' },
        payment: { executor: 'shared-iterations', vus: 1, iterations: 2, startTime: '2s', exec: 'payOrder' },
        cancellation: { executor: 'shared-iterations', vus: 1, iterations: 2, startTime: '3s', exec: 'cancelOrder' },
    },
    load: {
        inventory: { executor: 'constant-vus', vus: 6, duration: '20s', exec: 'readInventory' },
        order: { executor: 'constant-vus', vus: 4, duration: '20s', exec: 'createOrder' },
        payment: { executor: 'constant-vus', vus: 2, duration: '20s', exec: 'payOrder' },
        cancellation: { executor: 'constant-vus', vus: 2, duration: '20s', exec: 'cancelOrder' },
    },
    stress: {
        inventory: { executor: 'ramping-vus', startVUs: 2, stages: [{ duration: '10s', target: 10 }, { duration: '20s', target: 20 }, { duration: '10s', target: 0 }], exec: 'readInventory' },
        order: { executor: 'ramping-vus', startVUs: 1, stages: [{ duration: '10s', target: 8 }, { duration: '20s', target: 15 }, { duration: '10s', target: 0 }], exec: 'createOrder' },
        payment: { executor: 'constant-vus', vus: 4, duration: '30s', exec: 'payOrder' },
        cancellation: { executor: 'constant-vus', vus: 4, duration: '30s', exec: 'cancelOrder' },
    },
};

if (!profileScenarios[profile]) {
    throw new Error(`Unsupported K6_PROFILE '${profile}'. Use smoke, load, or stress.`);
}

export const options = {
    scenarios: profileScenarios[profile],
    thresholds: {
        checks: ['rate>0.99'],
        http_req_failed: ['rate<0.01'],
        http_req_duration: ['p(95)<1000'],
        workflow_errors: ['rate<0.01'],
    },
};

function jsonHeaders() {
    return { headers: { 'Content-Type': 'application/json' } };
}

function post(path, body) {
    return http.post(`${baseUrl}${path}`, JSON.stringify(body), jsonHeaders());
}

function mark(response, expectedStatus, label) {
    const passed = check(response, {
        [`${label} status ${expectedStatus}`]: (item) => item.status === expectedStatus,
    });
    workflowErrors.add(!passed);
    return passed;
}

export function setup() {
    const sku = `K6-${Date.now()}-${Math.floor(Math.random() * 100000)}`;
    const response = post('/api/products', {
        sku,
        name: 'InventoryFlow k6 load fixture',
        initialQuantity: 100000,
    });
    if (!mark(response, 201, 'fixture inventory')) {
        throw new Error(`Cannot create load-test fixture: ${response.status} ${response.body}`);
    }
    return { sku };
}

export function readInventory(data) {
    const response = http.get(`${baseUrl}/api/products/${data.sku}/inventory`);
    mark(response, 200, 'inventory read');
    sleep(0.1);
}

export function createOrder(data) {
    const response = post('/api/orders', { sku: data.sku, quantity: 1 });
    mark(response, 201, 'order create');
    sleep(0.1);
}

export function payOrder(data) {
    const response = post('/api/orders', { sku: data.sku, quantity: 1 });
    if (mark(response, 201, 'payment order create')) {
        const order = response.json();
        const payment = post('/api/payments/confirm', {
            orderId: order.id,
            paymentId: `K6-PAY-${__VU}-${__ITER}`,
        });
        if (mark(payment, 200, 'payment confirm')) {
            const duplicate = post('/api/payments/confirm', {
                orderId: order.id,
                paymentId: `K6-PAY-${__VU}-${__ITER}`,
            });
            mark(duplicate, 200, 'payment idempotent replay');
        }
    }
    sleep(0.1);
}

export function cancelOrder(data) {
    const response = post('/api/orders', { sku: data.sku, quantity: 1 });
    if (mark(response, 201, 'cancel order create')) {
        const order = response.json();
        const cancelled = http.post(`${baseUrl}/api/orders/${order.id}/cancel`);
        mark(cancelled, 200, 'order cancel');
    }
    sleep(0.1);
}
