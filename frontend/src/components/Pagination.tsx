export default function Pagination({page, pages, total, onChange}:{page:number, pages:number, total:number, onChange:(p:number)=>void}){
  if(pages<=1) return null
  return <div className="flex" style={{justifyContent:'space-between',alignItems:'center',marginTop:10}}>
    <span className="muted">Total {total} • Page {page}/{pages}</span>
    <div className="flex">
      <button className="btn" disabled={page<=1} onClick={()=>onChange(page-1)}>Prev</button>
      <span className="chip">{page}</span>
      <button className="btn" disabled={page>=pages} onClick={()=>onChange(page+1)}>Next</button>
    </div>
  </div>
}
