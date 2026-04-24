<template>
  <div class="restocking">
    <div class="page-header">
      <h2>Restocking Recommendations</h2>
      <p>Purchase order recommendations based on stock levels, demand forecasts, and your budget</p>
    </div>

    <div v-if="loading" class="loading">Loading recommendations...</div>
    <div v-else-if="error" class="error">{{ error }}</div>
    <div v-else>

      <!-- Summary cards -->
      <div class="stats-grid">
        <div class="stat-card critical">
          <div class="stat-label">Critical</div>
          <div class="stat-value">{{ priorityCounts.critical }}</div>
          <div class="stat-sub">below reorder + rising demand</div>
        </div>
        <div class="stat-card high">
          <div class="stat-label">High Priority</div>
          <div class="stat-value">{{ priorityCounts.high }}</div>
          <div class="stat-sub">below reorder point</div>
        </div>
        <div class="stat-card medium">
          <div class="stat-label">Medium Priority</div>
          <div class="stat-value">{{ priorityCounts.medium }}</div>
          <div class="stat-sub">approaching reorder + rising demand</div>
        </div>
        <div class="stat-card budget">
          <div class="stat-label">Within Budget</div>
          <div class="stat-value">{{ filteredRecommendations.length }}</div>
          <div class="stat-sub">of {{ recommendations.length }} total recommendations</div>
        </div>
      </div>

      <!-- Budget ceiling input -->
      <div class="card budget-card">
        <div class="budget-row">
          <div class="budget-label">
            <strong>Budget Ceiling</strong>
            <span>Recommendations are filtered to fit within this amount, prioritised by urgency</span>
          </div>
          <div class="budget-input-wrap">
            <span class="currency-symbol">$</span>
            <input
              type="number"
              v-model.number="budgetCeiling"
              class="budget-input"
              min="0"
              step="1000"
            />
          </div>
          <div class="budget-summary">
            <span class="budget-used">${{ formatNumber(budgetedCost) }}</span>
            <span class="budget-sep"> / </span>
            <span class="budget-total">${{ formatNumber(totalCost) }} total needed</span>
          </div>
        </div>
        <div class="budget-bar-track">
          <div class="budget-bar-fill" :style="{ width: budgetPercent + '%' }"></div>
        </div>
      </div>

      <!-- Recommendations table -->
      <div class="card">
        <div class="card-header">
          <h3 class="card-title">Recommended Purchase Orders</h3>
          <span class="card-sub" v-if="filteredRecommendations.length < recommendations.length">
            Showing {{ filteredRecommendations.length }} of {{ recommendations.length }} — increase budget to see more
          </span>
        </div>

        <div v-if="filteredRecommendations.length === 0" class="empty">
          No recommendations fit within the current budget. Try increasing the budget ceiling.
        </div>

        <div v-else class="table-container">
          <table class="restock-table">
            <thead>
              <tr>
                <th>Priority</th>
                <th>Item</th>
                <th>Warehouse</th>
                <th>Stock vs Reorder</th>
                <th>Demand Trend</th>
                <th>Suggested Qty</th>
                <th>Unit Cost</th>
                <th>Line Cost</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="rec in filteredRecommendations" :key="rec.sku">
                <td><span :class="getPriorityClass(rec.priority)">{{ rec.priority }}</span></td>
                <td>
                  <div class="item-name">{{ rec.name }}</div>
                  <div class="item-sku">{{ rec.sku }}</div>
                </td>
                <td>{{ rec.warehouse }}</td>
                <td>
                  <div class="stock-cell">
                    <span :class="getStockClass(rec)">{{ rec.quantity_on_hand }}</span>
                    <span class="stock-sep"> / </span>
                    <span class="reorder-point">{{ rec.reorder_point }}</span>
                  </div>
                  <div class="stock-bar-track">
                    <div class="stock-bar-fill" :class="getStockClass(rec)" :style="{ width: getStockBarWidth(rec) + '%' }"></div>
                  </div>
                </td>
                <td><span :class="getTrendClass(rec.trend)">{{ rec.trend }}</span></td>
                <td class="qty-cell">{{ rec.suggested_quantity }}</td>
                <td>${{ formatNumber(rec.unit_cost) }}</td>
                <td class="cost-cell">${{ formatNumber(rec.estimated_cost) }}</td>
              </tr>
            </tbody>
            <tfoot>
              <tr>
                <td colspan="7" class="total-label">Total estimated cost</td>
                <td class="total-value">${{ formatNumber(budgetedCost) }}</td>
              </tr>
            </tfoot>
          </table>
        </div>
      </div>

    </div>
  </div>
</template>

<script>
import { ref, computed, watch, onMounted } from 'vue'
import { api } from '../api'
import { useFilters } from '../composables/useFilters'

export default {
  name: 'Restocking',
  setup() {
    const { selectedLocation, selectedCategory, getCurrentFilters } = useFilters()

    const loading = ref(true)
    const error = ref(null)
    const recommendations = ref([])
    const budgetCeiling = ref(50000)

    const PRIORITY_ORDER = { critical: 0, high: 1, medium: 2 }

    const filteredRecommendations = computed(() => {
      const sorted = [...recommendations.value].sort(
        (a, b) => PRIORITY_ORDER[a.priority] - PRIORITY_ORDER[b.priority]
      )
      let remaining = budgetCeiling.value
      return sorted.filter(rec => {
        if (rec.estimated_cost <= remaining) {
          remaining -= rec.estimated_cost
          return true
        }
        return false
      })
    })

    const totalCost = computed(() =>
      recommendations.value.reduce((sum, r) => sum + r.estimated_cost, 0)
    )

    const budgetedCost = computed(() =>
      filteredRecommendations.value.reduce((sum, r) => sum + r.estimated_cost, 0)
    )

    const budgetPercent = computed(() =>
      totalCost.value === 0 ? 0 : Math.min(100, (budgetedCost.value / budgetCeiling.value) * 100)
    )

    const priorityCounts = computed(() => ({
      critical: recommendations.value.filter(r => r.priority === 'critical').length,
      high: recommendations.value.filter(r => r.priority === 'high').length,
      medium: recommendations.value.filter(r => r.priority === 'medium').length
    }))

    const loadData = async () => {
      try {
        loading.value = true
        error.value = null
        const filters = getCurrentFilters()
        recommendations.value = await api.getRestockingRecommendations({
          warehouse: filters.warehouse,
          category: filters.category
        })
      } catch (err) {
        error.value = 'Failed to load recommendations: ' + err.message
      } finally {
        loading.value = false
      }
    }

    const formatNumber = (num) =>
      Number(num).toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 })

    const getPriorityClass = (priority) => ({
      critical: 'badge danger',
      high: 'badge warning',
      medium: 'badge info'
    }[priority] || 'badge')

    const getTrendClass = (trend) => ({
      increasing: 'trend-up',
      decreasing: 'trend-down',
      stable: 'trend-stable'
    }[trend] || '')

    const getStockClass = (rec) =>
      rec.quantity_on_hand <= rec.reorder_point ? 'stock-low' : 'stock-ok'

    const getStockBarWidth = (rec) =>
      Math.min(100, (rec.quantity_on_hand / (rec.reorder_point * 2)) * 100)

    watch([selectedLocation, selectedCategory], loadData)
    onMounted(loadData)

    return {
      loading, error, recommendations, budgetCeiling,
      filteredRecommendations, totalCost, budgetedCost, budgetPercent, priorityCounts,
      formatNumber, getPriorityClass, getTrendClass, getStockClass, getStockBarWidth
    }
  }
}
</script>

<style scoped>
.restocking { padding: 0; }

.stats-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 1rem;
  margin-bottom: 1.5rem;
}

.stat-card {
  background: white;
  border-radius: 12px;
  padding: 1.25rem 1.5rem;
  box-shadow: 0 1px 3px rgba(0,0,0,0.08);
  border-left: 4px solid #e2e8f0;
}
.stat-card.critical { border-left-color: #ef4444; }
.stat-card.high     { border-left-color: #f59e0b; }
.stat-card.medium   { border-left-color: #3b82f6; }
.stat-card.budget   { border-left-color: #10b981; }

.stat-label { font-size: 0.8rem; color: #64748b; font-weight: 600; margin-bottom: 0.25rem; }
.stat-value { font-size: 2rem; font-weight: 700; color: #0f172a; line-height: 1; }
.stat-sub   { font-size: 0.72rem; color: #94a3b8; margin-top: 0.25rem; }

.card {
  background: white;
  border-radius: 12px;
  padding: 1.5rem;
  margin-bottom: 1.5rem;
  box-shadow: 0 1px 3px rgba(0,0,0,0.08);
}

.budget-card { padding: 1.25rem 1.5rem; }

.budget-row {
  display: flex;
  align-items: center;
  gap: 1.5rem;
  margin-bottom: 0.75rem;
  flex-wrap: wrap;
}

.budget-label { flex: 1; min-width: 180px; }
.budget-label strong { display: block; font-size: 0.9rem; color: #1e293b; margin-bottom: 0.1rem; }
.budget-label span { font-size: 0.78rem; color: #64748b; }

.budget-input-wrap {
  display: flex;
  align-items: center;
  border: 1px solid #e2e8f0;
  border-radius: 8px;
  overflow: hidden;
  background: #f8fafc;
}
.currency-symbol {
  padding: 0.5rem 0.6rem;
  font-size: 0.9rem;
  color: #64748b;
  background: #f1f5f9;
  border-right: 1px solid #e2e8f0;
}
.budget-input {
  border: none;
  background: transparent;
  padding: 0.5rem 0.75rem;
  font-size: 0.9rem;
  color: #1e293b;
  width: 120px;
  outline: none;
}

.budget-summary { display: flex; align-items: center; gap: 0.25rem; font-size: 0.9rem; }
.budget-used  { font-weight: 700; color: #10b981; }
.budget-sep   { color: #94a3b8; }
.budget-total { color: #64748b; }

.budget-bar-track {
  height: 6px;
  background: #f1f5f9;
  border-radius: 3px;
  overflow: hidden;
}
.budget-bar-fill {
  height: 100%;
  background: linear-gradient(to right, #10b981, #3b82f6);
  border-radius: 3px;
  transition: width 0.3s ease;
}

.card-header { display: flex; align-items: center; justify-content: space-between; margin-bottom: 1rem; }
.card-title  { font-size: 1.1rem; font-weight: 600; color: #0f172a; }
.card-sub    { font-size: 0.78rem; color: #f59e0b; font-weight: 500; }

.restock-table { width: 100%; border-collapse: collapse; font-size: 0.875rem; }
.restock-table th {
  background: #f8fafc; padding: 0.65rem 0.75rem;
  text-align: left; font-weight: 600; color: #64748b;
  border-bottom: 2px solid #e2e8f0; white-space: nowrap;
}
.restock-table td { padding: 0.65rem 0.75rem; border-bottom: 1px solid #f1f5f9; vertical-align: middle; }
.restock-table tr:hover td { background: #f8fafc; }
.restock-table tfoot td { border-top: 2px solid #e2e8f0; border-bottom: none; }

.item-name { font-weight: 600; color: #1e293b; }
.item-sku  { font-size: 0.75rem; color: #94a3b8; font-family: monospace; margin-top: 1px; }

.stock-cell { display: flex; align-items: center; gap: 0.15rem; font-size: 0.85rem; margin-bottom: 4px; }
.stock-low  { color: #ef4444; font-weight: 700; }
.stock-ok   { color: #10b981; font-weight: 600; }
.stock-sep  { color: #94a3b8; }
.reorder-point { color: #64748b; }

.stock-bar-track { height: 4px; background: #f1f5f9; border-radius: 2px; overflow: hidden; width: 80px; }
.stock-bar-fill  { height: 100%; border-radius: 2px; }
.stock-bar-fill.stock-low { background: #ef4444; }
.stock-bar-fill.stock-ok  { background: #10b981; }

.qty-cell  { font-weight: 600; color: #1e293b; }
.cost-cell { font-weight: 600; color: #1e293b; text-align: right; }

.total-label { text-align: right; font-weight: 600; color: #64748b; padding-top: 0.75rem; }
.total-value { font-weight: 700; color: #0f172a; font-size: 1rem; text-align: right; padding-top: 0.75rem; }

.badge { padding: 0.2rem 0.6rem; border-radius: 9999px; font-size: 0.75rem; font-weight: 600; text-transform: capitalize; }
.badge.danger  { background: #fee2e2; color: #991b1b; }
.badge.warning { background: #fef3c7; color: #92400e; }
.badge.info    { background: #dbeafe; color: #1e40af; }

.trend-up     { color: #ef4444; font-weight: 600; font-size: 0.82rem; }
.trend-down   { color: #10b981; font-weight: 600; font-size: 0.82rem; }
.trend-stable { color: #64748b; font-size: 0.82rem; }

.empty {
  text-align: center; padding: 2rem;
  color: #94a3b8; font-size: 0.9rem;
}

.loading { text-align: center; padding: 3rem; color: #64748b; }
.error   { background: #fee2e2; color: #991b1b; padding: 1rem; border-radius: 8px; margin: 1rem 0; }
</style>
