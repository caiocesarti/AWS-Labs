// Replace with your API Gateway HTTP API Invoke URL before deploying
// Example: https://<api-id>.execute-api.<region>.amazonaws.com/prod/produtos
const API_URL = '<YOUR_API_GATEWAY_URL>/prod/produtos';
let produtosCache = [];

const overlay = document.getElementById('modal-overlay');
const modalTitle = document.getElementById('modal-title');
const modalBody = document.querySelector('.modal-body');
const btnConfirm = document.getElementById('modal-confirm-btn');
const btnCancel = document.getElementById('modal-cancel-btn');

btnCancel.addEventListener('click', () => hideModal());

function showModal(title, contentNode, onConfirm) {
  modalTitle.textContent = title;
  modalBody.replaceChildren(contentNode);
  btnConfirm.onclick = async () => {
    await onConfirm();
    hideModal();
  };
  overlay.classList.remove('hidden');
}

function hideModal() {
  overlay.classList.add('hidden');
  modalBody.replaceChildren();
}

function createProductRow(produto) {
  const tr = document.createElement('tr');

  const tdId = document.createElement('td');
  tdId.textContent = String(produto.id ?? '');

  const tdNome = document.createElement('td');
  tdNome.textContent = String(produto.nome ?? '');

  const tdPreco = document.createElement('td');
  const precoNum = Number.parseFloat(produto.preco);
  tdPreco.textContent = `R$ ${Number.isFinite(precoNum) ? precoNum.toFixed(2) : '0.00'}`;

  const tdQtd = document.createElement('td');
  tdQtd.textContent = String(produto.quantidade ?? 0);

  const tdActions = document.createElement('td');
  const btnEdit = document.createElement('button');
  btnEdit.type = 'button';
  btnEdit.className = 'btn-action';
  btnEdit.textContent = 'Editar';
  btnEdit.addEventListener('click', () => showEditModal(produto));

  const btnDelete = document.createElement('button');
  btnDelete.type = 'button';
  btnDelete.className = 'btn-action';
  btnDelete.textContent = 'Excluir';
  btnDelete.addEventListener('click', () => showDeleteModal(produto));

  tdActions.append(btnEdit, btnDelete);
  tr.append(tdId, tdNome, tdPreco, tdQtd, tdActions);
  return tr;
}

function renderProducts(produtos) {
  const tbody = document.getElementById('produtos-lista');
  tbody.replaceChildren();

  if (produtos.length === 0) {
    const tr = document.createElement('tr');
    const td = document.createElement('td');
    td.colSpan = 5;
    td.textContent = 'Nenhum produto cadastrado';
    tr.appendChild(td);
    tbody.appendChild(tr);
    return;
  }

  for (const produto of produtos) {
    tbody.appendChild(createProductRow(produto));
  }
}

async function carregarProdutos() {
  try {
    const resp = await fetch(API_URL);
    if (!resp.ok) throw new Error(`HTTP ${resp.status}`);
    const data = await resp.json();
    produtosCache = Array.isArray(data) ? data : (data.produtos || []);
    renderProducts(produtosCache);
  } catch (err) {
    console.error('Erro ao carregar produtos:', err);
    alert('Erro ao carregar produtos');
  }
}

function buildInputGroup(labelText, id, type, value, opts = {}) {
  const group = document.createElement('div');
  group.className = 'form-group';

  const label = document.createElement('label');
  label.htmlFor = id;
  label.textContent = labelText;

  const input = document.createElement('input');
  input.type = type;
  input.id = id;
  input.value = String(value ?? '');
  if (opts.readOnly) input.readOnly = true;
  if (opts.step) input.step = opts.step;

  group.append(label, input);
  return group;
}

function showEditModal(produto) {
  const fragment = document.createDocumentFragment();
  fragment.append(
    buildInputGroup('ID', 'edit-id', 'text', produto.id, { readOnly: true }),
    buildInputGroup('Nome', 'edit-nome', 'text', produto.nome),
    buildInputGroup('Preço', 'edit-preco', 'number', produto.preco, { step: '0.01' }),
    buildInputGroup('Quantidade', 'edit-quantidade', 'number', produto.quantidade)
  );

  showModal(`Editar Produto ${produto.id}`, fragment, async () => {
    const updated = {
      nome: document.getElementById('edit-nome').value.trim(),
      preco: Number.parseFloat(document.getElementById('edit-preco').value),
      quantidade: Number.parseInt(document.getElementById('edit-quantidade').value, 10)
    };
    const resp = await fetch(`${API_URL}/${encodeURIComponent(produto.id)}`, {
      method: 'PUT',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(updated)
    });
    if (!resp.ok) throw new Error(`HTTP ${resp.status}`);
    await carregarProdutos();
  });
}

function showDeleteModal(produto) {
  const p = document.createElement('p');
  p.append('Tem certeza que deseja excluir o produto ');
  const strong = document.createElement('strong');
  strong.textContent = `${produto.id} — ${produto.nome}`;
  p.append(strong, '?');

  showModal('Confirmar Exclusão', p, async () => {
    const resp = await fetch(`${API_URL}/${encodeURIComponent(produto.id)}`, {
      method: 'DELETE'
    });
    if (!resp.ok) throw new Error(`HTTP ${resp.status}`);
    await carregarProdutos();
  });
}

async function cadastrarProduto() {
  const produto = {
    id: document.getElementById('produtoId').value.trim(),
    nome: document.getElementById('produtoNome').value.trim(),
    preco: Number.parseFloat(document.getElementById('produtoPreco').value),
    quantidade: Number.parseInt(document.getElementById('produtoQuantidade').value, 10)
  };
  if (!produto.id || !produto.nome) {
    alert('Preencha ID e Nome');
    return;
  }
  try {
    const resp = await fetch(API_URL, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(produto)
    });
    if (resp.status === 409) {
      alert('ID já existe');
      return;
    }
    if (!resp.ok) throw new Error(`HTTP ${resp.status}`);
    await carregarProdutos();
  } catch (err) {
    console.error('Erro ao cadastrar produto:', err);
    alert('Erro ao cadastrar produto');
  }
}

async function buscarProduto() {
  const id = document.getElementById('searchId').value.trim();
  if (!id) {
    alert('Digite um ID para buscar');
    return;
  }
  try {
    const resp = await fetch(`${API_URL}/${encodeURIComponent(id)}`);
    if (resp.status === 404) {
      alert('Produto não encontrado');
      return;
    }
    if (!resp.ok) throw new Error(`HTTP ${resp.status}`);
    const produto = await resp.json();
    renderProducts([produto]);
  } catch (err) {
    console.error('Erro ao buscar produto:', err);
    alert('Erro ao buscar produto');
  }
}

window.addEventListener('DOMContentLoaded', carregarProdutos);
