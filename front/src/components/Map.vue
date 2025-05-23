<template>
<div>
    <h1>청년센터찾기</h1>
</div>
<form @submit.prevent="searchCenter">
    <input type="text" v-model="keyword" placeholder="검색어를 입력하세요">
    <button type="submit">검색</button>
</form>
<div id="map" style="width:1020px;height:600px;"></div>
<div class="results">
    <h2>검색 결과</h2>
    <ul>
        <li v-for="(place,index) in searchResults" :key="index" @click="focusPlace(index)">
            <!-- for문 돌려서 검색결과 출력, index로 특정 장소 선택 시 마커 활성화-->
             {{ place.place_name }} - {{ place.address_name }}
        </li>
    </ul>
</div>
</template>


<script setup>
    import { ref, onMounted } from 'vue'

    const MAP_API_KEY = import.meta.env.VITE_MAP_API_KEY
    const keyword = ref('')
    const searchResults = ref([])
    let map = null
    let ps = null
    let markers = []
    let infowindow = null

    const initMap = (lat, lng) => {
        const container = document.getElementById('map')
        const options = {
            center: new window.kakao.maps.LatLng(lat, lng),
            level: 3,
        }
        map = new window.kakao.maps.Map(container, options)
        ps = new window.kakao.maps.services.Places()
    }

    const searchCenter = () => {
        if (!keyword.value || !ps || !map) return

        // 초기화
        markers.forEach(marker => marker.setMap(null))
        markers = []
        if (infowindow) infowindow.close()
        searchResults.value = []

        ps.keywordSearch(keyword.value, function (data, status) {
            if (status === window.kakao.maps.services.Status.OK) {
                const bounds = new window.kakao.maps.LatLngBounds()

                data.forEach((place, index) => {
                    const position = new window.kakao.maps.LatLng(place.y, place.x)
                    const marker = new window.kakao.maps.Marker({
                        map,
                        position,
                    })

                    markers.push(marker)
                    searchResults.value.push(place)
                    bounds.extend(position)

                    marker.addListener('click', () => {
                        showInfo(place, marker) 
                    })
                })

                map.setBounds(bounds)
            }
        })
    }

    const showInfo = (place, marker) => {
        if (infowindow) infowindow.close()
            infowindow = new window.kakao.maps.InfoWindow({
                content: `<div style="padding:5px;font-size:14px;">${place.place_name}</div>`,
            })
        infowindow.open(map, marker)
    }

    const focusPlace = (index) => {
        const place = searchResults.value[index]
        const marker = markers[index]
        map.panTo(marker.getPosition())
        showInfo(place, marker)
    }

    onMounted(() => {
        navigator.geolocation.getCurrentPosition(pos => {
            const { latitude, longitude } = pos.coords
            if (!document.querySelector('#kakao-map-script')) {
                const script = document.createElement('script')
                script.id = 'kakao-map-script'
                script.src = `//dapi.kakao.com/v2/maps/sdk.js?appkey=${MAP_API_KEY}&libraries=services&autoload=false`
                script.onload = () => {
                    window.kakao.maps.load(() => {
                        initMap(latitude, longitude)
                    })
                }
                document.head.appendChild(script)
                } else {
                    window.kakao.maps.load(() => {
                        initMap(latitude, longitude)
                    })
                }   
        })
    })

</script>

<style scoped>
.results {
  margin-top: 16px;
  padding: 12px;
  background-color: #f6f6f6;
}
.results ul {
  list-style: none;
  padding: 0;
}
.results li {
  padding: 8px;
  border-bottom: 1px solid #ddd;
  cursor: pointer;
}
.results li:hover {
  background-color: #e0f7ff;
}

</style>